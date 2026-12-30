"""Miniature camera lens, 7 elements, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.14359, 0.028394, -0.06336, 0.1952, -0.2872, 0.26631, -0.1051, 0.006722),
    2: (33.348, -0.068733, 0.11807, 0.39546, -1.3554, 1.9127, -1.2267, 0.28261),
    3: (-1.3926, -0.21396, 0.19465, 0.41366, -1.5299, 2.0917, -1.3062, 0.28147),
    4: (-1.3245, -0.18408, 0.045672, -0.14406, 0.51444, -1.1183, 1.2099, -0.45721),
    5: (7.4402, -0.040567, 0.0084811, -0.41424, 1.0632, -1.6965, 1.5207, -0.51204),
    6: (-33.676, -0.5041, 0.7968, -1.0057, 0.73731, -0.20999, -0.063942, 0.043368),
    7: (-82.582, -0.54759, 0.74122, -0.73389, 0.53665, -0.24067, 0.043804, 0.0083175),
    8: (59.075, -0.16291, 0.14883, -0.089517, 0.030975, -0.00058577, -0.0031618, 0.00073074),
    9: (12.896, 0.048289, 0.10318, -0.41456, 0.60492, -0.5181, 0.24091, -0.046901),
    10: (4.4834, -0.18428, 0.34455, -0.47596, 0.39897, -0.21132, 0.062367, -0.007488),
    11: (-2.1424, -0.078746, 0.039998, -0.11179, 0.087039, -0.035947, 0.007408, -0.00053705),
    12: (-2.2182, 0.11872, -0.22002, 0.13346, -0.048749, 0.011031, -0.0014203, 7.9463e-05),
    13: (4.2189, -0.26508, 0.10834, -0.026602, 0.0071938, -0.0018446, 0.00026415, -1.4549e-05),
    14: (-9.1396, -0.16583, 0.078474, -0.031146, 0.0078798, -0.0011119, 7.7275e-05, -2.0528e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.121, 0.351, 1.544),  # 1
    (7.01, 0.03, None),
    (2.073, 0.258, 1.544),
    (1.698, 0.163, None),
    (5.505, 0.658, 1.544),  # 5
    (-2.74, 0.031, None),
    (-4.684, 0.23, 1.64),
    (9.516, 0.446, None),
    (-4.359, 0.398, 1.64),
    (-4.362, 0.123, None),  # 10
    (1.809, 0.32, 1.733),
    (2.747, 0.582, None),
    (2.181261, 0.25, 1.733),
    (1.104072, 0.175, None),
    (0.0, 0.21, 1.516),  # 15
    (0.0, 0.375, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
