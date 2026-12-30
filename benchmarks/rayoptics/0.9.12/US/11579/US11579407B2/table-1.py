"""Telephoto lens, 3 elements, 27.5 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (25.6401, 0.0035767, -6.4803e-05, -1.439e-05, 3.219e-06, -3.1641e-07, 1.6087e-08, -3.553e-10, -3.1181e-13, 8.99e-14),
    2: (-95.131, 0.0059695, -0.00014415, -4.3665e-05, 1.1941e-05, -1.4866e-06, 1.0555e-07, -4.343e-09, 9.7517e-11, -9.7195e-13),
    4: (-3.4588, 0.0030375, -0.00020078, -3.3157e-05, 1.1404e-05, -1.5672e-06, 1.2074e-07, -5.3357e-09, 1.2519e-10, -1.2018e-12),
    5: (-1.1831, -0.0053202, 0.00068665, -0.00015604, 3.2836e-05, -4.8406e-06, 4.607e-07, -2.6843e-08, 8.6993e-10, -1.2039e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.6788, 1.0357, 1.546),  # 1
    (-36.8444, 0.619, None),
    (0.0, 0.0286, None),
    (4.055, 1.3161, 1.666),
    (2.6931, 1.8386, None),  # 5
    (26.5768, 1.0355, 1.642),
    (-19.1283, 5.0396, None),
    (0.0, 0.21, 1.517),
    (0.0, 17.735698, None),  # 9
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
