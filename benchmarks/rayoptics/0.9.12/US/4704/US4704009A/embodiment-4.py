"""Projection television lens, 106.039 mm F/1.15, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-105.058, -2.14658e-09, 3.96503e-13, -1.36503e-15, 4.71382e-20),
    2: (171.773, 6.0305e-08, 2.1265e-11, -4.58825e-15, 3.19582e-19),
    3: (-0.099413, -5.08379e-08, 2.23594e-11, -1.49012e-14, 4.30892e-18),
    4: (-1014.5, 5.56705e-07, 5.865e-12, 5.4357e-15, 2.10615e-18),
    7: (-0.162178, -5.0057e-06, 3.29928e-09, -1.78049e-12, 2.8415e-16),
    8: (-153904.0, -1.39105e-06, 1.1109e-09, -3.55644e-13, 4.53993e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4087.131, 8.91, 1.49383),  # 1
    (1179.832, 112.0, None),
    (66.561, 21.3, 1.49383),
    (1055.444, 13.42, None),
    (339.916, 13.6, 1.59143),  # 5
    (-190.262, 57.63, None),
    (-54.495, 4.0, 1.49383),
    (2316.795, 18.94, None),
    (0.0, 11.3, 1.50701),  # 9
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
