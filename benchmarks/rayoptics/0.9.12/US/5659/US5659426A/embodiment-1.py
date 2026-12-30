"""Zoom lens, 11 elements, 6 to 48 mm, f/2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18
    1: (0.61482, 16.8779, 4.86976, 6.12785),
    2: (11.8729, 5.61982, 8.04957, 2.94803),
    3: (14.06786, 3.42486, 4.09546, 6.90214),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -4.4585e-05, -5.5274e-07, 7.8809e-09, 1e-20),
    13: (0.0, 2.3647e-05, 2.0864e-07, -7.4683e-09, 1e-20),
    19: (0.0, -0.00015257, 8.0617e-07, 1.3478e-07, 1e-20),
    20: (0.0, 0.00012023, 2.4274e-06, 1.0051e-07, 1e-20),
}  # fmt: skip


def rows(d5, d10, d16, d18):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (45.94143, 1.0, 1.85504),  # 1
        (22.01467, 3.8, 1.642544),
        (-69.97295, 0.1, None),
        (14.75249, 2.1, 1.776511),
        (23.21524, d5, None),  # 5
        (24.12819, 0.9, 1.80832),
        (5.86273, 2.2, None),
        (-7.2353, 0.9, 1.751509),
        (8.64659, 2.2, 1.85504),
        (-43.46206, d10, None),  # 10
        (0.0, 2.0, None),
        (-120.73781, 2.2, 1.57125),
        (-16.62767, 0.1, None),
        (17.30747, 4.8, 1.54344),
        (-9.43606, 1.0, 1.85504),  # 15
        (-14.6362, d16, None),
        (-29.78563, 1.0, 1.8393),
        (31.12567, d18, None),
        (37.46728, 3.0, 1.51872),
        (-9.91911, 5.0, None),  # 20
        (0.0, 4.52, 1.54622),
        (0.0, 1.65, 1.51872),
        (0.0, 0.80026, None),  # 23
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
