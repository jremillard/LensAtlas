"""Zoom lens, 10 elements, 6.898 to 19.67 mm, f/3.57 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d21
    1: (0.5, 6.24, 7.21, 2.61, 3.12),
    2: (3.71, 2.99, 5.05, 5.29, 2.66),
    3: (5.73, 1.0, 1.2, 9.07, 2.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.31125e-05, -1.49859e-07, 1.31609e-07, -6.1043e-09),
    6: (0.0, -1.07939e-05, 2.74948e-06, -1.35732e-08, -3.44642e-09),
    13: (0.0, 7.10303e-06, 5.21257e-06, 8.01135e-07, -4.0737e-08),
    14: (0.0, 0.000485355, 1.71401e-05, 2.3766e-08, 0.0),
    20: (0.0, -0.000310795, 2.67988e-05, 2.65967e-08, -1.19394e-07),
    21: (0.0, -0.000420742, 3.97404e-05, 1.06118e-09, -1.23676e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (295.026, 0.8, 1.92286),  # 1
        (11.061, 1.4, None),
        (0.0, 7.4, 1.834),
        (0.0, 0.15, None),
        (16.187, 2.4, 1.77377),  # 5
        (-15.754, d6, None),
        (144.141, 0.7, 1.883),
        (14.573, 1.15, None),
        (-10.681, 0.7, 1.883),
        (15.091, 1.9, 1.92286),  # 10
        (-29.145, d11, None),
        (0.0, d12, None),
        (8.042, 4.01, 1.58313),
        (-22.78, 0.2, None),
        (6.659, 3.68, 1.497),  # 15
        (74.227, 0.8, 1.84666),
        (4.449, d17, None),
        (27.385, 0.8, 1.84666),
        (12.421, 0.2, None),
        (10.83, 2.5, 1.48749),  # 20
        (-12.101, d21, None),
        (0.0, 0.88, 1.54771),
        (0.0, 0.89, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 25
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
