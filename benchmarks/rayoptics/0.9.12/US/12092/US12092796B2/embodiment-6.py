"""Miniature camera lens, 7 elements, 6.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0071, -0.00714, 0.00478, -0.01828, 0.028262, -0.02524, 0.013155, -0.00398, 0.000638, -4.2e-05),
    3: (-99.0, 0.046839, -0.08581, 0.25225, -0.37954, 0.3256, -0.16921, 0.05279, -0.00911, 0.00067),
    4: (8.3024, -0.00289, -0.15224, 0.50556, -0.81362, 0.76827, -0.44572, 0.15606, -0.0302, 0.002478),
    5: (0.4855, -0.02531, 0.092674, -0.24634, 0.35391, -0.27815, 0.099679, 0.006704, -0.01521, 0.003011),
    6: (-98.9967, 0.081203, 0.29809, -0.96227, 1.7655, -2.032, 1.4589, -0.62231, 0.14341, -0.01385),
    7: (72.1497, 0.066055, 0.41989, -1.2419, 2.5555, -3.5636, 3.1481, -1.6223, 0.43616, -0.04685),
    8: (5.3016, 0.024201, 0.19426, -0.49586, 1.1441, -2.0955, 2.4535, -1.6496, 0.58074, -0.08295),
    9: (-2.0804, -0.00708, -0.10275, 0.34118, -0.59449, 0.44265, 0.063773, -0.33597, 0.21333, -0.04533),
    10: (-99.0, -0.15514, -0.01102, -0.72296, 3.1077, -7.4521, 10.887, -9.4691, 4.4912, -0.89048),
    11: (59.8438, -0.08748, 0.064475, -0.75596, 2.7765, -5.5566, 6.8551, -5.0997, 2.0962, -0.36512),
    12: (0.1145, 0.20292, -0.17203, 0.19602, -0.71023, 1.1539, -0.92701, 0.3972, -0.08672, 0.007565),
    13: (-47.5857, -0.00831, 0.42898, -0.81604, 0.71197, -0.35929, 0.1081, -0.01827, 0.001402, -1.5e-05),
    14: (-32.5855, -0.08722, 0.17174, -0.0621, -0.07128, 0.073016, -0.02833, 0.005649, -0.00058, 2.36e-05),
    15: (79.7738, -0.20509, 0.29814, -0.35526, 0.28006, -0.1421, 0.044878, -0.0084, 0.000848, -3.5e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.907, None),  # 1
    (1.9033, 1.1025, 1.55),
    (-11.5095, 0.0334, None),
    (5.5694, 0.2, 1.67),
    (2.3374, 0.1412, None),  # 5
    (24.6387, 0.2575, 1.67),
    (27.9844, 0.03, None),
    (3.651, 0.5703, 1.55),
    (3.5283, 0.6371, None),
    (-499.8546, 0.2, 1.61),  # 10
    (10.9675, 1.027, None),
    (-1.9572, 0.2, 1.55),
    (-2.4026, 0.2119, None),
    (-2.2572, 0.6892, 1.67),
    (-18.9668, 0.0306, None),  # 15
    (0.0, 0.12, 1.52),
    (0.0, 0.0994, None),  # 17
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
