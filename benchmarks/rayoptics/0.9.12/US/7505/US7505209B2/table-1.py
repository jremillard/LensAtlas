"""Projection lens, 9 elements, 5.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.7669, 2.23926e-05, -2.4159e-08, 1.53738e-11, -4.57973e-15),
    2: (-10.0254, 4.71049e-05, 4.4933e-08, -8.23393e-12, 1.82609e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (117.6608, 4.0, 1.52),  # 1
    (35.6956, 9.6716, None),
    (31.5627, 3.24, 1.65),
    (15.7686, 11.1842, None),
    (-180.6161, 2.73, 1.59),  # 5
    (20.6557, 54.5687, None),
    (45.8669, 3.71, 1.72),
    (-194.5185, 31.3991, None),
    (42.9152, 5.78, 1.49),
    (-12.6281, 1.24, 1.81),  # 10
    (56.9428, 1.0481, None),
    (30.97, 5.06, 1.69),
    (-30.97, 2.1069, None),
    (23.3646, 1.21, 1.76),
    (11.2029, 7.56, 1.5),  # 15
    (-41.314, 4.5, None),
    (0.0, 10.0, 1.52),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.49),
    (0.0, 0.48, None),  # 20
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
print(json.dumps(out))
