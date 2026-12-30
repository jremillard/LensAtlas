"""Miniature camera lens, 7 elements, 4.84 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2353, -0.0093729, 0.02781, -0.084339, 0.13604, -0.12044, 0.050103, 0.00011294, -0.0072832, 0.001787),
    2: (0.3117, -0.015521, -0.047637, 0.18647, -0.43552, 0.62633, -0.55078, 0.28871, -0.082438, 0.0098371),
    3: (5.6245, -0.089905, 0.01917, -0.1509, 0.42462, -0.6129, 0.56408, -0.33306, 0.11361, -0.01696),
    4: (6.2257, -0.048762, -0.038302, 0.10766, -0.28954, 0.55455, -0.60881, 0.37961, -0.12644, 0.017269),
    5: (72.617, 0.035598, 0.036573, -0.13697, 0.26977, -0.37991, 0.36176, -0.21367, 0.072095, -0.010694),
    6: (80.0, -0.028794, 0.074709, -0.14524, 0.24545, -0.32356, 0.28359, -0.15499, 0.04836, -0.0062185),
    7: (-80.0, -0.096145, 0.070495, -0.21547, 0.55206, -0.87355, 0.83746, -0.48101, 0.15246, -0.020505),
    8: (-80.0, -0.060118, -0.037215, 0.11292, -0.16058, 0.14596, -0.085589, 0.031124, -0.0062953, 0.0005339),
    9: (32.7276, 0.025178, -0.038244, 0.055954, -0.056662, 0.034974, -0.013505, 0.0031702, -0.00041132, 2.2615e-05),
    10: (-6.5301, 0.016782, -0.0048524, 0.012993, -0.013079, 0.0064849, -0.0019306, 0.00035252, -3.6485e-05, 1.6401e-06),
    11: (0.5491, -0.014546, -0.020648, 0.010008, -0.0025989, 0.00036867, -1.2848e-05, -3.9857e-06, 5.7053e-07, -2.3774e-08),
    12: (-1.5127, 0.00032902, -0.029014, 0.014984, -0.0045673, 0.00090781, -0.00011558, 9.0294e-06, -3.9385e-07, 7.3483e-09),
    13: (-0.2128, 0.0071021, -0.022151, 0.008317, -0.0012203, 5.8204e-05, 5.4295e-06, -9.088e-07, 4.8456e-08, -9.4583e-10),
    14: (-7.3156, -0.016324, -0.0048598, 0.0015722, -0.00015265, 5.5032e-06, -3.953e-07, 7.7808e-08, -5.6411e-09, 1.3402e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9453, 0.5648, 1.55),  # 1
    (4.2509, 0.3134, None),
    (4.8909, 0.24, 1.67),
    (3.9082, 0.1466, None),
    (40.5105, 0.3481, 1.55),  # 5
    (-31.1573, 0.2432, None),
    (18.906, 0.4443, 1.68),
    (19.5948, 0.4486, None),
    (-12.0569, 0.45, 1.61),
    (-3.2899, 0.1, None),  # 10
    (3.7224, 0.4107, 1.67),
    (3.2867, 0.9894, None),
    (-4.9568, 0.3798, 1.62),
    (6.0704, 0.1911, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.37, None),  # 16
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
