"""Projection television lens, 9 lenses, f = 224.84 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.759106, -9.37794e-09, 2.42698e-12, 4.1435e-16, -3.24464e-20),
    4: (-3.3191, 2.11392e-08, 2.81408e-12, 5.8679e-16, -4.26418e-20),
    15: (-5.0, -3.25251e-07, -1.94707e-11, 1.50776e-16, -1.07923e-19),
    16: (-5.0, -2.78553e-07, -2.63582e-11, 1.68622e-15, -1.19529e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (180.39177, 32.802875, 1.59149),  # 1
    (752.21962, 2.205591, None),
    (332.29388, 12.0, 1.49413),
    (550.0062, 23.699219, None),
    (-1835.35903, 7.36588, 1.62421),  # 5
    (163.29793, 39.763999, None),
    (235.23342, 30.699717, 1.59149),
    (-9968.80675, 5.0, None),
    (295.3916, 35.0, 1.59149),
    (-398.57115, 5.103304, None),  # 10
    (-524.56807, 7.36588, 1.62421),
    (358.70769, 6.160862, None),
    (368.86416, 35.0, 1.59149),
    (-344.14859, 82.092444, None),
    (-619.28043, 12.0, 1.49413),  # 15
    (-621.10919, 35.56828, None),
    (-123.63279, 6.388897, 1.62421),
    (0.0, 15.0, 1.40186),
    (0.0, 11.0, 1.53968),
    (0.0, 0.0, None),  # 20
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
