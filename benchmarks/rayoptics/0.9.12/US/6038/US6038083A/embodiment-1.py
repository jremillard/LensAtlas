"""Zoom lens, 7 elements, 21.7 to 61.3 mm, f/5.1 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14
    1: (3.43, 7.38, 3.654697),
    2: (2.75, 0.07, 39.95035),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.29568, -0.000153406, -1.26331e-08, 1.08191e-08, -1.09177e-09),
    4: (0.39885, -0.000100998, 2.41393e-06, -4.69687e-08, 4.59592e-10),
    8: (3.77048, 0.000158714, 3.13457e-06, -3.78335e-08, 3.72225e-10),
    9: (2.45235, 0.000646386, -4.30159e-07, -3.12001e-08, 1.20938e-09),
    10: (7.23019, 0.000470639, -1.81706e-06, -3.65633e-08, 9.82233e-10),
}  # fmt: skip


def rows(d4, d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-13.311, 1.47, 1.84665),  # 1
        (-18.369, 0.1, None),
        (21.037, 2.37, 1.51824),
        (100.544, d4, None),
        (-45.95, 1.79, 1.48749),  # 5
        (-26.574, 0.1, None),
        (29.204, 2.59, 1.49577),
        (-15.882, d8, None),
        (-14.627, 1.45, 1.49023),
        (-22.485, 0.1, None),  # 10
        (-193.684, 1.6, 1.80518),
        (-42.751, 3.8, None),
        (-8.379, 1.07, 1.66704),
        (-66.348, d14, None),  # 14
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
