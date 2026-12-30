"""Wide-angle lens, 7 elements, 3.28 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.1597, 0.098098, -0.048821, 0.022141, -0.0072268, 0.0014997, -0.00015882, -1.1153e-06, 2.0529e-06, -1.4603e-07),
    2: (-3.0328, 0.12524, -0.047381, -0.011844, 0.045367, -0.04152, 0.018843, -0.0046145, 0.00058577, -3.0363e-05),
    3: (0.0854, -0.016254, -0.00077185, -0.22692, 0.64946, -1.117, 1.161, -0.69258, 0.21892, -0.028527),
    4: (0.2564, 0.026231, -0.27033, 1.6257, -6.4316, 15.89, -24.572, 23.318, -12.392, 2.8306),
    6: (75.224, -0.0088248, 0.025829, -0.41084, 2.0583, -6.1208, 11.282, -12.724, 8.079, -2.2137),
    7: (1.5557, -0.36824, 0.83609, -1.7574, 2.9038, -3.5847, 3.0766, -1.7028, 0.54006, -0.074036),
    8: (-35.0112, -0.23068, 0.41141, -0.74795, 1.0296, -1.015, 0.66942, -0.27571, 0.063483, -0.0061996),
    9: (-0.3781, -0.075139, -0.0036691, 0.067055, -0.086998, 0.060094, -0.025183, 0.0064698, -0.00094808, 6.0996e-05),
    10: (-0.2056, 0.058644, -0.21696, 0.50783, -0.85685, 1.0138, -0.83644, 0.48418, -0.19612, 0.054488),
    11: (0.0376, -0.28108, 0.15542, 0.099457, -0.41494, 0.48512, -0.32051, 0.13524, -0.037576, 0.006796),
    12: (-0.9732, -0.28023, 0.35674, -0.31695, 0.18595, -0.073593, 0.019576, -0.0034194, 0.00037077, -2.1355e-05),
    13: (-0.9763, 0.16673, -0.16479, 0.1774, -0.11054, 0.042647, -0.011071, 0.0020195, -0.00026157, 2.3608e-05),
    14: (-0.78, -0.056204, -0.11413, 0.11981, -0.058096, 0.01724, -0.0034055, 0.00046269, -4.3497e-05, 2.7825e-06),
    15: (-0.9965, -0.27043, 0.11544, -0.035368, 0.0076528, -0.0011916, 0.00013631, -1.1599e-05, 7.3167e-07, -3.3288e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.8012, 0.4595, 1.54),  # 1
    (6.739, 0.6295, None),
    (2.7698, 0.3476, 1.57),
    (3.9062, 0.2815, None),
    (0.0, 0.0751, None),  # 5
    (16.7996, 0.9982, 1.54),
    (-2.9, 0.1021, None),
    (3.1937, 0.373, 1.67),
    (3.2382, 0.556, None),
    (-3.4573, 0.588, 1.54),  # 10
    (2.8288, 0.035, None),
    (1.6822, 1.1827, 1.55),
    (-1.4863, 0.0424, None),
    (3.0989, 0.6431, 1.65),
    (1.0408, 0.7051, None),  # 15
    (0.0, 0.21, 1.51),
    (0.0, 0.6814, None),  # 17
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
