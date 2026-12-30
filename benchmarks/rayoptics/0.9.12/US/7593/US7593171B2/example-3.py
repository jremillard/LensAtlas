"""Zoom lens, 17 elements, 16.48 to 34.01 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.82  # no value depends on it

POSITIONS = {  # d9, d16, d23, d31
    1: (26.31, 0.11, 9.55, 38.686388),
    2: (10.54, 5.32, 5.53, 45.640599),
    3: (1.51, 10.67, 0.18, 55.552282),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.61425e-05, -2.56938e-08, 3.58029e-11, -2.96463e-14, 1.05468e-17),
    2: (0.0, -4.20003e-07, -8.13666e-09, 2.06654e-11, -1.5409e-14, 0.0),
    5: (0.0, 1.81457e-05, 1.54225e-09, -1.21902e-10, 2.80858e-13, -2.5161e-16),
    31: (0.0, 6.92791e-06, -3.05818e-10, 3.43712e-11, 3.97409e-14, -3.78651e-16),
}  # fmt: skip


def rows(d9, d16, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (288.06, 2.2, 1.772499),  # 1
        (21.847, 9.23, None),
        (179.064, 1.6, 1.772499),
        (35.728, 0.16, 1.5164),
        (45.896, 5.55, None),  # 5
        (-87.955, 1.6, 1.43875),
        (77.176, 0.15, None),
        (41.548, 4.2, 1.720467),
        (302.524, d9, None),
        (53.939, 1.0, 1.805181),  # 10
        (24.342, 5.4, 1.54072),
        (-379.7, 0.15, None),
        (98.598, 2.55, 1.772499),
        (-203.219, 4.58, None),
        (59.105, 3.8, 1.622992),  # 15
        (-80.72, d16, None),
        (0.0, 1.9, None),
        (-108.231, 1.4, 1.882997),
        (96.824, 2.41, None),
        (-38.412, 1.1, 1.762001),  # 20
        (22.989, 5.5, 1.84666),
        (-84.335, 1.23, None),
        (0.0, d23, None),
        (32.62, 8.5, 1.496999),
        (-21.18, 1.2, 1.84666),  # 25
        (-33.328, 0.2, None),
        (536.674, 1.2, 1.834),
        (20.978, 6.95, 1.496999),
        (-107.98, 0.2, None),
        (209.444, 2.9, 1.6779),  # 30
        (-122.514, d31, None),  # 31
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
