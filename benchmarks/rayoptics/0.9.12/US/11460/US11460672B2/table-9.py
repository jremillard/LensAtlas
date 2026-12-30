"""Wide-angle lens, 7 elements, 5.21 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-90.4932, 0.0095439, 0.0088811, -0.0079197, 0.0054746, -0.0028282, 0.00096904, -0.00020946, 2.5775e-05, -1.3715e-06),
    2: (-92.3017, 0.018313, 0.016857, -0.02507, 0.026749, -0.019133, 0.0088112, -0.0025255, 0.0004078, -2.8144e-05),
    3: (0.2822, -0.0239, 0.026962, -0.043474, 0.049968, -0.03965, 0.020664, -0.0067378, 0.0012274, -8.8939e-05),
    4: (2.5276, -0.034457, 0.012399, -0.018398, 0.032973, -0.044098, 0.037707, -0.019259, 0.0053558, -0.00060944),
    6: (-99.0, -0.017452, -0.0071607, 0.0058246, -0.008864, 0.0071372, -0.0033786, 0.00090243, -0.00013065, 1.6906e-05),
    7: (0.9514, -0.016713, -0.014605, 0.022701, -0.033158, 0.030576, -0.01812, 0.0066602, -0.0013864, 0.00012516),
    8: (0.0319, 0.010938, -0.029685, 0.0077449, 0.023497, -0.030366, 0.018397, -0.0061483, 0.0010824, -7.7947e-05),
    9: (0.9308, 0.076178, -0.14298, 0.10256, -0.046059, 0.013963, -0.0027552, 0.00032641, -2.0481e-05, 5.6202e-07),
    10: (99.0, 0.10418, -0.11493, 0.075932, -0.03619, 0.012164, -0.0027819, 0.0004088, -3.4726e-05, 1.2937e-06),
    11: (0.9335, -0.021681, 0.033797, -0.018643, 0.0045996, -0.00035654, -8.0399e-05, 2.2528e-05, -2.1109e-06, 7.1679e-08),
    12: (-3.9334, 0.024706, -0.02122, 0.0050098, -0.00053011, -4.6776e-06, 7.1014e-06, -7.8397e-07, 4.2914e-08, -1.075e-09),
    13: (-0.3386, 0.043701, -0.037699, 0.011949, -0.002301, 0.00028633, -2.3292e-05, 1.2025e-06, -3.5758e-08, 4.6505e-10),
    14: (-0.9499, -0.098476, 0.0054459, 0.0018083, -0.00042335, 4.4844e-05, -2.8023e-06, 1.0589e-07, -2.2455e-09, 2.0588e-11),
    15: (-0.9966, -0.11575, 0.0226, -0.0031238, 0.00029516, -1.8759e-05, 7.8575e-07, -2.076e-08, 3.1306e-10, -2.0546e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.5406, 0.3, 1.68),  # 1
    (-8.5433, 0.03, None),
    (2.9138, 0.5369, 1.55),
    (5.2784, 0.1674, None),
    (0.0, 0.3219, None),  # 5
    (43.209, 0.761, 1.55),
    (-4.7958, 1.0443, None),
    (-1.9912, 0.3, 1.68),
    (-4.285, 0.03, None),
    (-96.349, 0.7756, 1.55),  # 10
    (-6.0193, 0.03, None),
    (2.6396, 0.5441, 1.67),
    (4.1505, 0.9689, None),
    (2.1855, 0.5585, 1.54),
    (1.4093, 0.8839, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.2374, None),  # 17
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
