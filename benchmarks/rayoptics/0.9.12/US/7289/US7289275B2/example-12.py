"""Zoom lens, 7 elements, 4.29 to 25.3 mm, f/2.5 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (22.31, 3.54, 4.16, 0.501508),
    2: (4.94, 16.87, 3.5, 0.507083),
    3: (1.78, 30.62, 2.42, 0.513657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (16.6792, 3.2989e-05, -3.75031e-06, 7.54949e-08, -8.64945e-10),
    2: (-1.28756, 0.00063845, 5.28748e-06, -1.0726e-07, 7.71211e-10),
    8: (-3.0031, 0.00138557, -1.77869e-05, 5.11304e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (33.847, 1.8, 1.882997),  # 1
        (5.319, 2.49, None),
        (9.526, 1.75, 1.92286),
        (16.478, d4, None),
        (0.0, 0.2, None),  # 5
        (10.394, 1.45, 1.639999),
        (62.083, 0.1, None),
        (6.334, 2.1, 1.772499),
        (-51.827, 1.55, 2.0033),
        (5.096, 0.55, None),  # 10
        (22.577, 1.2, 1.834),
        (-21.511, d12, None),
        (12.44, 1.6, 1.51633),
        (110.419, d14, None),
        (0.0, 1.0, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
