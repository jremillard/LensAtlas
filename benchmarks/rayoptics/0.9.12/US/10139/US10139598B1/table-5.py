"""Miniature camera lens, 7 elements, 3.811 mm, f/1.723. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.38137, -0.001839, 0.034953, -0.097456, 0.17429, -0.1799, 0.098236, -0.019832),
    2: (11.928, -0.14623, 0.12505, -0.0097156, -0.18276, 0.22426, -0.11452, 0.020597),
    3: (13.92, -0.25257, 0.24462, -0.03339, -0.29877, 0.30309, -0.10412, -0.0018391),
    4: (6.7509, -0.16481, 0.14018, -0.039028, -0.057291, -0.36371, 0.6443, -0.32095),
    5: (49.323, -0.059871, -0.027345, 0.30798, -1.3978, 2.5083, -2.2109, 0.77316),
    6: (0.0, -0.03469, -0.036422, -0.008795, 0.00080184, -0.0042768, -0.0025618, 0.0061291),
    7: (0.0, -0.021919, 0.0020224, 0.0024129, 0.004773, 0.0045242, -0.00062816, -7.3143e-05),
    8: (95.234, -0.095799, 0.11245, -0.14808, 0.005797, 0.16428, -0.15755, 0.050245),
    9: (9.2782, -0.2964, 0.30068, -0.37177, 0.31532, -0.25733, 0.14583, -0.03946),
    10: (-103.11, -0.23984, 0.02082, 0.20237, -0.33296, 0.2658, -0.10282, 0.014902),
    11: (95.947, -0.013048, -0.1174, 0.13902, -0.12319, 0.064144, -0.017147, 0.0018347),
    12: (-31.933, 0.062604, -0.0053941, -0.047461, 0.029597, -0.008014, 0.0010642, -5.5678e-05),
    13: (1.6128, -0.24428, 0.19564, -0.089241, 0.025468, -0.0043207, 0.00039706, -1.5075e-05),
    14: (-14.019, -0.14922, 0.098122, -0.046079, 0.012949, -0.0021033, 0.00018202, -6.414e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.76, 0.575, 1.5435),  # 1
    (3.889, 0.084, None),
    (4.121, 0.196, 1.6614),
    (2.801, 0.19, None),
    (7.401, 0.281, 1.5435),  # 5
    (-10.898, 0.09, None),
    (15.082, 0.353, 1.5435),
    (47.444, 0.31, None),
    (4.145, 0.226, 1.6355),
    (4.12, 0.182, None),  # 10
    (-19.838, 0.296, 1.847),
    (-3.255, 0.58, None),
    (-5.207, 0.245, 1.5348),
    (1.844, 0.3, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.428, None),  # 16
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
