"""Miniature camera lens, 7 elements, 6.24 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0053, -0.0022182, -0.0034003, 0.0067692, -0.010752, 0.01005, -0.0058682, 0.0020567, -0.00039941, 3.2584e-05),
    3: (-3.888, -0.020453, 0.03411, -0.014404, -0.01411, 0.027124, -0.019957, 0.0079222, -0.0016672, 0.00014643),
    4: (-99.0, -0.042262, 0.050898, -0.028622, -0.015703, 0.048686, -0.043157, 0.019529, -0.0045598, 0.000436),
    5: (0.0446, -0.16583, 0.16043, -0.2572, 0.29242, -0.15056, -0.013425, 0.053502, -0.023278, 0.0033471),
    6: (0.0055, -0.17171, 0.12855, -0.18111, 0.15156, 0.12687, -0.37405, 0.31056, -0.11563, 0.016477),
    7: (-0.9357, -0.014341, 0.059291, -0.1768, 0.70261, -1.4553, 1.9388, -1.6482, 0.79829, -0.16419),
    8: (-5.0656, -0.032574, 0.063471, 0.14309, -0.46019, 0.8752, -1.0278, 0.70357, -0.25304, 0.036969),
    9: (-1.3453, -0.058853, 0.10474, -0.082533, 0.20809, -0.43352, 0.57696, -0.46958, 0.20494, -0.034113),
    10: (-99.0, -0.10876, -0.17367, 1.0238, -3.7515, 8.3668, -11.663, 9.889, -4.6772, 0.94438),
    11: (38.7387, -0.10384, -0.0193, 0.18065, -0.63873, 1.2377, -1.4406, 1.0009, -0.3852, 0.063491),
    12: (-72.9014, -0.14562, 0.05627, -0.20255, 0.32428, -0.355, 0.25809, -0.11121, 0.025436, -0.0023745),
    13: (-97.0044, -0.10677, -0.04659, 0.071134, -0.081032, 0.055173, -0.017032, 0.0014873, 0.00028263, -4.8242e-05),
    14: (2.575, -0.33324, 0.41588, -0.38706, 0.27976, -0.14146, 0.046799, -0.0095591, 0.0010917, -5.3343e-05),
    15: (53.4826, -0.33172, 0.3565, -0.31, 0.20655, -0.096737, 0.029904, -0.005778, 0.00063122, -2.9673e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8777, None),  # 1
    (1.881, 1.2487, 1.55),
    (-11.0386, 0.03, None),
    (-192.5649, 0.24, 1.67),
    (2.6064, 0.0525, None),  # 5
    (2.092, 0.2655, 1.65),
    (2.6358, 0.3979, None),
    (13.7865, 0.24, 1.55),
    (4.2393, 0.436, None),
    (1428.6226, 0.3611, 1.67),  # 10
    (-11.6243, 0.6825, None),
    (4.2837, 0.24, 1.55),
    (3.8016, 0.5379, None),
    (-4.6475, 0.4176, 1.54),
    (25.996, 0.3921, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2982, None),  # 17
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
