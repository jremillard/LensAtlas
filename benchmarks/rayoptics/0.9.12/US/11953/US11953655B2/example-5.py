"""Miniature camera lens, 7 elements, 4.11 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0771, -0.0044051, 0.01306, -0.035834, 0.055479, -0.052407, 0.030425, -0.010626, 0.0020494, -0.00016802),
    2: (-4.7185, -0.037631, 0.19187, -0.35951, 0.40187, -0.29598, 0.1436, -0.043918, 0.0076198, -0.00056619),
    3: (0.4873, -0.13081, 0.40775, -0.73498, 0.8217, -0.61445, 0.30254, -0.092817, 0.015861, -0.001129),
    4: (0.0731, -0.11212, 0.21894, -0.32557, 0.28872, -0.1442, 0.019283, 0.01749, -0.0098448, 0.0017131),
    5: (0.9768, -0.022708, 0.065389, -0.079116, 0.10127, -0.079702, 0.04484, -0.01753, 0.0038118, -0.00022535),
    6: (25.0, -0.0086125, -0.038994, 0.18973, -0.46256, 0.72732, -0.70576, 0.41641, -0.13526, 0.018754),
    7: (-99.0, -0.031123, -0.063067, 0.11406, -0.31098, 0.56002, -0.63518, 0.43332, -0.16174, 0.025287),
    8: (-99.0, -0.086937, -0.054755, 0.28689, -0.63243, 0.71937, -0.48525, 0.19996, -0.047243, 0.0049337),
    9: (-61.4367, 0.051357, -0.54136, 1.26, -1.6555, 1.3106, -0.64781, 0.19928, -0.035547, 0.0028397),
    10: (-36.3998, 0.036336, -0.42391, 0.79717, -0.82133, 0.50253, -0.186, 0.040796, -0.0048791, 0.00024538),
    11: (-50.0641, 0.06774, -0.15091, 0.06247, 0.058962, -0.091398, 0.052572, -0.016061, 0.0025767, -0.00017022),
    12: (-6.0634, 0.080834, -0.070306, -0.037547, 0.086596, -0.055578, 0.018408, -0.0034126, 0.0003368, -1.3816e-05),
    13: (-17.3677, -0.11311, -0.048498, 0.072443, -0.030273, 0.0068412, -0.00093816, 7.8589e-05, -3.7252e-06, 7.6945e-08),
    14: (-0.4462, -0.21195, 0.10059, -0.037747, 0.01015, -0.0018827, 0.0002197, -1.4179e-05, 3.9031e-07, -9.0509e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.365, 0.7536, 1.81),  # 1
    (7.6265, 0.04, None),
    (3.7208, 0.24, 1.67),
    (1.8138, 0.1732, None),
    (3.7497, 0.4571, 1.55),  # 5
    (14.4691, 0.4038, None),
    (-25.7531, 0.4328, 1.55),
    (-200.0, 0.1342, None),
    (2.9783, 0.25, 1.67),
    (2.7437, 0.2471, None),  # 10
    (7.0065, 0.5776, 1.55),
    (-2.0377, 0.3598, None),
    (-4.2784, 0.3, 1.54),
    (2.2952, 0.3653, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.4, None),  # 16
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
