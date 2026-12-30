"""Zoom lens, 6 elements, 5.8 to 16.7 mm, f/3.6 to 3.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d9, d11, d17
    1: (22.033, 7.034, 3.125, 0.99752),
    2: (8.278, 16.244, 7.669, 0.996369),
    3: (0.6, 14.414, 17.177, 0.996483),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0003977, 4.8251e-06, -1.3574e-07, 8.2447e-10),
    2: (0.0, 0.00012088, 3.7656e-06, 2.3199e-07, -7.3492e-09),
    8: (0.0, 0.00053711, 2.209e-05, -4.8503e-06, 2.1033e-07),
    9: (0.0, 0.0014617, 8.4785e-05, -9.723e-06, 6.2378e-07),
    15: (0.0, 0.0011315, -5.8783e-05, 6.3291e-06, -1.8581e-07),
}  # fmt: skip


def rows(d4, d9, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-11.725, 1.2, 1.4931),  # 1
        (13.872, 1.41, None),
        (0.0, 7.0, 1.84666),
        (0.0, d4, None),
        (6.761, 2.562, 1.7545),  # 5
        (35.072, 0.6, None),
        (0.0, 0.6, None),
        (18.236, 0.8, 1.84666),
        (8.198, d9, None),
        (39.487, 2.334, 1.4931),  # 10
        (-13.184, d11, None),
        (21.757, 0.8, 1.84666),
        (9.428, 0.175, None),
        (10.828, 2.272, 1.50467),
        (-70.639, 1.665, None),  # 15
        (0.0, 2.0, 1.5168),
        (0.0, d17, None),  # 17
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
