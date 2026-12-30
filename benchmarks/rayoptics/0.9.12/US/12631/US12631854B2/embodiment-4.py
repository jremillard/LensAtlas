"""Miniature camera lens, 7 elements, 5.345 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.028, 0.015007, 0.0051176, -0.0069022, 0.014176, -0.016529, 0.011517, -0.0047266, 0.0010541, -0.0001002),
    2: (-69.398, 0.018965, -0.034937, 0.088561, -0.14736, 0.15154, -0.096924, 0.037233, -0.007819, 0.00068635),
    3: (43.497, 0.018523, -0.0032301, 0.018002, -0.020378, 0.0096588, 0.00036751, -0.0022154, 0.00093586, -0.00013425),
    4: (61.639, 0.021509, -0.00089687, 0.037427, -0.05994, 0.057148, -0.044421, 0.028803, -0.01134, 0.0019149),
    5: (-119.87, -0.04615, 0.028369, -0.13005, 0.31327, -0.45549, 0.40185, -0.21181, 0.061925, -0.0077508),
    6: (-422.51, -0.043426, 0.016102, -0.062418, 0.11528, -0.12226, 0.076013, -0.026012, 0.0042732, -0.00020642),
    7: (214.0, -0.062497, 0.058461, -0.15948, 0.25517, -0.24514, 0.14232, -0.04795, 0.0085949, -0.00063407),
    8: (1000.0, -0.060465, 0.051292, -0.11516, 0.14329, -0.10601, 0.047297, -0.012261, 0.0016942, -9.6578e-05),
    9: (-2.9222, -0.043458, 0.023923, -0.011388, -0.0020842, 0.0038984, -0.0017792, 0.00041303, -4.8139e-05, 2.2164e-06),
    10: (1.9675, -0.11875, 0.081765, -0.044039, 0.016648, -0.0048937, 0.0010721, -0.00015059, 1.1511e-05, -3.5715e-07),
    11: (-1.9012, -0.03661, -0.0086449, -0.0021997, 0.00084564, 0.00012976, -6.65e-05, 8.8822e-06, -5.2516e-07, 1.1936e-08),
    12: (-5.3721, 0.068684, -0.068718, 0.023396, -0.0049169, 0.00073129, -7.7093e-05, 5.351e-06, -2.1442e-07, 3.7097e-09),
    13: (-2.9849, -0.040926, 0.019376, -0.0044964, 0.00077229, -0.00010015, 8.9857e-06, -5.0966e-07, 1.6248e-08, -2.2066e-10),
    14: (-987.67, -0.033677, 0.015077, -0.0051775, 0.0011377, -0.00015928, 1.4087e-05, -7.5814e-07, 2.2585e-08, -2.8483e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.986, 0.907, 1.4959),  # 1
    (7.42, 0.209, None),
    (-1290.96, 0.25, 1.67),
    (13.803, 0.362, None),
    (-1081.893, 0.227, 2.1552),  # 5
    (-871.192, 0.285, None),
    (307.047, 0.328, 1.4959),
    (-83345.818, 0.444, None),
    (9.688, 0.398, 1.5584),
    (14.027, 0.295, None),  # 10
    (1.86, 0.308, 1.5168),
    (3.11, 1.035, None),
    (-1.982, 0.39, 1.5168),
    (-1709.105, 0.257, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.223, None),  # 16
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
