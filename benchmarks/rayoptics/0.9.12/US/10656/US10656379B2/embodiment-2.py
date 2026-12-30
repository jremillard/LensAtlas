"""Miniature camera lens, 6 elements, 4.113 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.51492, -0.009074004, 0.008977251, -0.013806402, 0.014392106, -0.009328232, 0.002825583, -0.000213605),
    2: (1.3263, -0.014488766, -0.001597668, 0.000729769, -0.000164232, -0.008986228, 0.007221664, -0.002223593),
    3: (-20.308, 0.00543788, -0.046515502, -0.002768063, 0.032529305, -0.068120273, 0.031808479, -0.002657476),
    4: (-0.21127, -0.070333113, -0.030646663, -0.041745019, 0.055953429, -0.061438286, 0.034588791, -0.005766492),
    5: (-9.8817e+39, -0.064816432, -0.051189314, -0.034091797, -0.007636385, 0.023949605, 0.001874669, -0.002692734),
    6: (-688580.0, -0.01594747, 0.052411995, -0.1448793, 0.15618614, -0.097257663, 0.023779202, 0.001272387),
    7: (6.8662, -0.02007256, 0.044767783, 0.056646003, -0.059096273, -0.009246291, 0.023043937, -0.004682213),
    8: (-0.27206, 0.004061225, -0.040269875, 0.064983598, -0.038293587, 0.015908947, -0.003093508, 0.000142693),
    9: (-4.5835, 0.009112154, -0.17818633, 0.3653334, -0.43092886, 0.2996083, -0.11088229, 0.01647973),
    10: (0.30858, -0.15789577, 0.24907967, -0.25881557, 0.17081812, -0.064028395, 0.0124, -0.00095),
    11: (-10.12, -0.15789577, 0.027227711, -0.001825282, -0.000218003, 1.66e-05, 4.77e-06, -5.51e-07),
    12: (-4.6871, -0.10553762, 0.017052899, -0.002938143, 0.000291744, -1.54e-05, 4.9e-07, -1.7e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.94, 0.352, 2.1271),  # 1
    (2.31, 0.286, None),
    (3.727, 0.447, 1.514),
    (12.601, 0.227, None),
    (-1465.937, 0.269, 1.6035),  # 5
    (-188.562, 0.144, None),
    (-3.759, 0.653, 1.53),
    (-1.655, 0.057, None),
    (-1.723, 0.249, 2.0931),
    (-3.829, 0.238, None),  # 10
    (1.559, 1.014, 1.6851),
    (1.78039, 0.636, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.615, None),  # 14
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
