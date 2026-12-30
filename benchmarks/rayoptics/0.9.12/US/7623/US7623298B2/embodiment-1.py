"""Zoom lens, 14 elements, 5.2 to 34.99 mm, f/3.54 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d13, d20, d23, d26, d30
    1: (15.2265, 0.4999, 8.0965, 0.9994, 10.7991, 0.548303),
    2: (3.7898, 4.2025, 1.4275, 9.3119, 16.8947, 0.52562),
    3: (0.5066, 16.1505, 0.4971, 17.703, 0.765, 0.529488),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000223, -9.31e-07, 1.06e-09, 1.53e-12),
    2: (0.0, 0.0002, 4.28e-07, 1.38e-08, -1.76e-10),
    9: (0.0, -5.87e-05, 4.7e-08, -6.47e-10, 3.54e-12),
    20: (0.0, -0.000327, 1.74e-06, -7.18e-07, 2.73e-08),
    21: (0.0, -4.6e-05, 1.97e-06, -6.33e-08, 1.57e-09),
    28: (0.0, -0.000268, 1.63e-05, -9.89e-07, 1.71e-08),
}  # fmt: skip


def rows(d8, d13, d20, d23, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (876.359, 1.0, 1.864),  # 1
        (12.574, 5.17, None),
        (0.0, 6.6, 1.92286),
        (0.0, 6.6, 1.92286),
        (0.0, 0.1, None),  # 5
        (62.088, 1.0, 1.834),
        (14.6, 1.88, 1.80518),
        (29.342, d8, None),
        (18.221, 2.77, 1.8061),
        (-55.564, 0.1, None),  # 10
        (37.802, 1.0, 1.84666),
        (15.727, 3.84, 1.497),
        (-18.243, d13, None),
        (-17.979, 1.0, 1.8061),
        (6.859, 0.17, None),  # 15
        (7.697, 1.55, 1.80809),
        (-72.436, 0.5, None),
        (0.0, 0.5, None),
        (371.376, 1.0, 1.7432),
        (11.44, d20, None),  # 20
        (16.989, 3.13, 1.497),
        (-8.024, 1.0, 1.80518),
        (-13.315, d23, None),
        (21.068, 3.82, 1.48749),
        (-8.624, 2.0, 1.7495),  # 25
        (-15.551, d26, None),
        (-8.0, 2.0, 1.51633),
        (-12.237, 2.3, None),
        (0.0, 0.8, 1.5),
        (0.0, d30, None),  # 30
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
