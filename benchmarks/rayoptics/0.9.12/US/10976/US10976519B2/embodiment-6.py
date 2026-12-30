"""Miniature camera lens, 7 elements, 3.58 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-14.2638, 0.19993, -0.3597, 0.63875, -1.1173, 1.5557, -1.567, 1.0278, -0.38378, 0.061344),
    3: (-16.7672, 0.0030611, -0.13098, 0.14136, -0.15461, 0.21269, -0.21545, 0.14684, -0.059606, 0.01038),
    4: (-16.1203, -0.0072882, -0.097942, 0.020214, 0.19029, -0.36293, 0.47797, -0.39855, 0.17523, -0.031126),
    5: (93.1408, -0.0085963, -0.12802, 0.17279, -0.079144, -0.02972, 0.062454, -0.049273, 0.024426, -0.0054507),
    6: (47.8312, 0.0001595, -0.15849, 0.24554, -0.23837, 0.20766, -0.22236, 0.19261, -0.087381, 0.015198),
    7: (-16.1148, 0.094168, -0.13971, 0.15609, -0.069295, -0.1042, 0.2194, -0.17424, 0.069183, -0.011236),
    8: (-90.0621, -0.051204, 0.076569, -0.17396, 0.309, -0.36252, 0.2722, -0.12697, 0.033765, -0.003928),
    9: (17.266, -0.085519, 0.0087705, 0.016182, -0.04045, 0.066374, -0.064766, 0.036578, -0.010978, 0.0013676),
    10: (1.5482, 0.031327, -0.094393, 0.04407, 0.02399, -0.069875, 0.058303, -0.025278, 0.0057492, -0.00053514),
    11: (99.0, 0.14141, -0.21812, 0.1725, -0.090983, 0.022676, 0.0019014, -0.0026705, 0.00062727, -5.1081e-05),
    12: (-37.3984, 0.17362, -0.2572, 0.20271, -0.13211, 0.060964, -0.017614, 0.0030213, -0.00028571, 1.1755e-05),
    13: (-23.7896, 0.11254, -0.10595, 0.035253, -0.0053033, 0.00035232, -5.7648e-05, 1.9369e-05, -2.5774e-06, 1.1741e-07),
    14: (-5.9571, -0.17409, 0.052651, 0.003838, -0.0079804, 0.0028088, -0.00051365, 5.3426e-05, -2.997e-06, 7.0571e-08),
    15: (-3.2211, -0.12148, 0.051575, -0.012156, -0.0002766, 0.0012555, -0.00040285, 6.0327e-05, -4.4455e-06, 1.295e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1475, None),  # 1
    (1.9666, 0.3694, 1.55),
    (2.6958, 0.1318, None),
    (2.8746, 0.4478, 1.55),
    (-13.4071, 0.101, None),  # 5
    (9.3572, 0.2044, 1.67),
    (2.8459, 0.393, None),
    (9.2278, 0.2979, 1.65),
    (10.0155, 0.2535, None),
    (4.336, 0.4679, 1.55),  # 10
    (-17.9344, 0.3323, None),
    (4.8589, 0.4359, 1.65),
    (3.1089, 0.2625, None),
    (1.687, 0.544, 1.55),
    (1.1906, 0.3652, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.1007, None),  # 17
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
