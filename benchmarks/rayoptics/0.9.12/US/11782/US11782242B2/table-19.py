"""Miniature camera lens, 8 elements, 6.51 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00068611, 3.8047e-05, 9.9092e-05, -3.8357e-05, 3.6359e-06, 1.6474e-06, -4.6363e-07, 0.0, 0.0),
    2: (0.0, -0.0064197, 0.0044425, -0.002163, 0.00071843, -0.00014445, 1.2421e-05, 0.0, 0.0, 0.0),
    3: (0.0, -0.022904, 0.010882, -0.0028278, -5.9839e-05, 0.00035324, -0.00011291, 1.2694e-05, 0.0, 0.0),
    4: (0.0, -0.017878, 0.011536, -0.0061213, 0.00379, -0.0018463, 0.00053883, -6.4657e-05, 0.0, 0.0),
    5: (-35.1474, 0.00038113, -0.0043704, 0.011014, -0.017375, 0.017112, -0.010354, 0.0038103, -0.00077285, 6.6132e-05),
    6: (0.0, -0.0051168, -0.002155, 0.00033878, -0.00027667, 0.00065694, -0.00061816, 0.00032695, -8.0272e-05, 7.1959e-06),
    7: (0.0, -0.0089151, -0.007987, 0.0045449, -0.0046717, 0.0020306, -0.00011193, -0.00032176, 0.00014255, -2.0543e-05),
    8: (0.0, 0.011213, -0.058767, 0.064217, -0.050482, 0.026872, -0.0097149, 0.0023289, -0.00033574, 2.1901e-05),
    9: (0.0, 0.0023023, -0.063372, 0.052823, -0.024184, 0.0043309, 0.0011828, -0.00077066, 0.00014921, -1.0365e-05),
    10: (0.0, -0.0055251, -0.030959, 0.02394, -0.010988, 0.0031467, -0.00050407, 2.9124e-05, 2.5335e-06, -3.2191e-07),
    11: (0.0, -0.0089166, 0.0030338, -0.0023055, 0.0011659, -0.00040808, 8.6961e-05, -1.1001e-05, 7.7278e-07, -2.3203e-08),
    12: (0.0, -0.042844, 0.016382, -0.0060743, 0.0021158, -0.00055446, 9.2985e-05, -9.2064e-06, 4.8922e-07, -1.0761e-08),
    13: (-10.8565, 0.0040118, -0.0046026, 0.00078875, -0.00022592, 5.6411e-05, -9.0338e-06, 8.6186e-07, -4.3564e-08, 8.8813e-10),
    14: (0.0, 0.023933, -0.006222, 0.00014424, 0.00014072, -2.9951e-05, 3.1645e-06, -1.8978e-07, 6.0883e-09, -8.0868e-11),
    15: (-2.3162, -0.0090522, 0.0012792, 4.2384e-05, -1.6748e-05, 1.3862e-06, -5.9807e-08, 1.4803e-09, -1.9996e-11, 1.1477e-13),
    16: (0.0, -0.022247, 0.0036892, -0.00053856, 5.5632e-05, -3.8195e-06, 1.6688e-07, -4.4194e-09, 6.4549e-11, -3.9965e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8563, 0.917, 1.55),  # 1
    (12.2998, 0.1888, None),
    (5.7132, 0.2502, 1.68),
    (3.6955, 0.2723, None),
    (10.884, 0.3387, 1.55),  # 5
    (17.0716, 0.2943, None),
    (-21.2373, 0.6636, 1.57),
    (-8.4593, 0.1131, None),
    (-19.0465, 0.3257, 1.68),
    (179.9953, 0.558, None),  # 10
    (32.4062, 0.444, 1.57),
    (78.8975, 0.4812, None),
    (3.6935, 0.695, 1.55),
    (-562.79, 0.9734, None),
    (-3.6147, 0.5, 1.54),  # 15
    (5.9431, 0.1747, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6429, None),  # 18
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
