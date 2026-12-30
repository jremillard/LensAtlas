"""Miniature camera lens, 6 elements, 5.88 mm, f/1.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (-0.126, 0.0023461, -0.0012016, -0.0027936, 0.011772, -0.020212, 0.020691, -0.014046, 0.006601, -0.0021849, 0.00050911, -8.1922e-05, 8.6837e-06, -5.4666e-07, 1.5506e-08),
    3: (0.001, -0.13222, 0.28834, -0.57087, 0.82522, -0.85364, 0.63619, -0.3451, 0.13702, -0.03972, 0.0082966, -0.0012135, 0.00011772, -6.7891e-06, 1.7585e-07),
    4: (-0.9568, -0.11929, 0.29847, -0.61609, 0.91593, -0.95952, 0.70549, -0.36028, 0.12316, -0.025057, 0.0015135, 0.00063274, -0.00018564, 2.1093e-05, -9.258e-07),
    5: (-85.9696, 0.064109, -0.10723, -0.22449, 1.5246, -3.4675, 4.5539, -3.9206, 2.3378, -0.98998, 0.29918, -0.063497, 0.0090402, -0.00077805, 3.0657e-05),
    6: (-4.5862, 0.070041, 0.0055864, -0.35922, 1.644, -3.7864, 5.3985, -5.2494, 3.6627, -1.8738, 0.70103, -0.18671, 0.03344, -0.0035964, 0.0001749),
    7: (0.4364, -0.10711, 0.54507, -2.6219, 11.583, -37.181, 84.468, -137.41, 161.38, -136.73, 82.635, -34.691, 9.6028, -1.575, 0.11589),
    8: (0.0099, -0.15887, -0.2498, 3.2122, -18.857, 71.577, -187.13, 346.51, -460.7, 440.91, -300.88, 142.72, -44.681, 8.2968, -0.6917),
    9: (0.761, -0.097812, 0.37958, -4.2704, 31.216, -150.89, 498.27, -1151.0, 1886.7, -2203.7, 1819.7, -1037.0, 387.8, -85.593, 8.4473),
    10: (99.0, -0.047713, 0.0036268, 0.14205, -0.66169, 1.4946, -2.08, 1.8668, -1.0543, 0.32097, -0.0043834, -0.036869, 0.01426, -0.0024058, 0.00016042),
    11: (99.0, -0.17785, 0.41756, -1.0906, 2.1635, -3.11, 3.1983, -2.3481, 1.2194, -0.43648, 0.10121, -0.012806, 0.00022462, 0.00014919, -1.3544e-05),
    12: (-14.3018, -0.30872, 0.23983, -0.1827, 0.1301, -0.057412, -0.01814, 0.052331, -0.042502, 0.020164, -0.0061779, 0.001239, -0.00015773, 1.1625e-05, -3.8064e-07),
    13: (-5.4144, -0.24406, 0.099245, 0.18871, -0.55416, 0.7759, -0.7125, 0.46003, -0.21396, 0.072068, -0.017422, 0.0029459, -0.0003307, 2.2137e-05, -6.6872e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.9539, None),  # 1
    (2.712, 0.865, 1.55),
    (2.9515, 0.02, None),
    (1.7771, 1.146, 1.55),
    (15.9443, 0.07, None),  # 5
    (-9.423, 0.2401, 1.67),
    (2.972, 0.2558, None),
    (1.6751, 0.2986, 1.67),
    (2.0979, 1.1213, None),
    (157.5473, 0.5526, 1.67),  # 10
    (136.2518, 0.3272, None),
    (2.5871, 0.33, 1.55),
    (2.0213, 0.1743, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.639, None),  # 15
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
