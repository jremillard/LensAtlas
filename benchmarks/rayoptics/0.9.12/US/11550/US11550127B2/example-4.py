"""Wide-angle lens, 8 elements, 4.59 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.14, -0.091933, 0.038158, -0.015752, 0.0086175, -0.0036658, 0.00089663, -0.00010755, 3.4409e-06, 2.4886e-07),
    2: (-0.0387, -0.072089, 0.049132, -0.025731, 0.002981, 0.0021801, -0.00025914, -0.00031871, 0.0001005, -8.743e-06),
    3: (-8.588, -0.027351, 0.040275, -0.040968, 0.032934, -0.030663, 0.020754, -0.0078253, 0.001495, -0.00011378),
    4: (1.9503, -0.2248, 0.32383, -0.35466, 0.28735, -0.17135, 0.072045, -0.019756, 0.0031193, -0.00021283),
    5: (0.2015, -0.1337, 0.25326, -0.2964, 0.24974, -0.15335, 0.066398, -0.019719, 0.0036252, -0.00030028),
    6: (2.0742, 0.044358, -0.050497, 0.081231, -0.11641, 0.12489, -0.092374, 0.042884, -0.011117, 0.0012339),
    7: (1.5103, -0.064117, 0.0096585, 0.0038707, -0.015961, 0.011294, 0.0013504, -0.0070468, 0.0048232, -0.0011884),
    8: (4.4581, -0.087908, 0.052335, -0.045314, -0.011106, 0.094119, -0.13108, 0.091512, -0.032099, 0.0042845),
    10: (9.1179, -0.032543, 0.019185, -0.079072, 0.1566, -0.22297, 0.22173, -0.14278, 0.053374, -0.0089925),
    11: (1.0517, -0.011337, 0.0013376, -0.038038, 0.056825, -0.047492, 0.022946, -0.0045226, -0.00084589, 0.00035701),
    12: (55.0, -3.5511e-05, 0.014887, -0.059549, 0.14151, -0.21748, 0.21108, -0.12546, 0.041726, -0.0058985),
    13: (-0.0977, -0.014713, -0.012779, 0.027929, -0.055018, 0.073314, -0.065782, 0.038, -0.012785, 0.0019367),
    14: (5.2246, -0.010871, 0.0071221, -0.038156, 0.04607, -0.035024, 0.016763, -0.0049192, 0.00080636, -5.5536e-05),
    15: (-11.6969, -0.016681, 0.01205, -0.018419, 0.013143, -0.0058506, 0.0016681, -0.00028526, 2.6345e-05, -1.0088e-06),
    16: (-1.009, 0.010717, -0.011008, 0.0041509, -0.00080694, 9.5175e-05, -7.0936e-06, 3.2791e-07, -8.6152e-09, 9.8589e-11),
    17: (-1.5843, -0.021702, 0.00056898, 0.00059769, -0.00017997, 2.6711e-05, -2.3595e-06, 1.2378e-07, -3.499e-09, 4.0261e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.1833, 0.2045, 1.63),  # 1
    (2.7693, 0.2179, None),
    (7.0, 0.3762, 1.73),
    (7.0, 0.03, None),
    (3.4421, 0.5269, 1.73),  # 5
    (-6.6866, 0.03, None),
    (3.0941, 0.3286, 1.65),
    (6.5306, 0.039, None),
    (0.0, 0.1488, None),
    (6.7393, 0.2, 1.76),  # 10
    (2.7303, 0.293, None),
    (30.1431, 0.4445, 1.49),
    (-5.1293, 0.9731, None),
    (-5.5313, 0.5153, 1.75),
    (-3.5515, 1.0548, None),  # 15
    (-3.8967, 0.2968, 1.6),
    (5.7157, 0.3237, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2869, None),  # 19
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
