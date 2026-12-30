"""Miniature camera lens, 7 elements, 5.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0817, -0.00571, 0.005517, -0.04135, 0.11333, -0.17342, 0.1492, -0.07284, 0.018776, -0.00198),
    3: (-99.0, 0.027877, 0.20574, -0.75934, 1.344, -1.4103, 0.9213, -0.37097, 0.084929, -0.00849),
    4: (8.1119, -0.06425, 0.35064, -1.1903, 2.2452, -2.4361, 1.5639, -0.58715, 0.11915, -0.01009),
    5: (0.1194, -0.12702, 0.61735, -2.6579, 6.6009, -9.4534, 8.0405, -4.0186, 1.0912, -0.12425),
    6: (60.821, 0.082325, 0.4548, -2.1766, 5.5843, -8.6388, 8.1609, -4.5739, 1.3947, -0.17827),
    7: (-99.0, 0.062658, 0.87288, -3.166, 7.5411, -12.556, 13.987, -9.5995, 3.6155, -0.57031),
    8: (5.5321, -0.08039, 0.72042, -1.9697, 3.6709, -5.0838, 5.3771, -3.9138, 1.6581, -0.30188),
    9: (-3.4005, -0.03818, -0.10843, 0.94851, -3.2501, 6.3964, -7.718, 5.6134, -2.2516, 0.38031),
    10: (56.6945, -0.17602, 0.080933, -1.3936, 5.8812, -14.673, 22.649, -21.208, 10.998, -2.4042),
    11: (-98.0175, -0.10547, 0.14843, -1.3265, 4.9205, -10.431, 13.701, -10.887, 4.8014, -0.89926),
    12: (0.0707, 0.27898, -0.41663, 0.76662, -1.8315, 2.6038, -2.0623, 0.91488, -0.21281, 0.020211),
    13: (-25.4299, 0.12895, 0.11585, -0.36185, 0.19478, 0.063377, -0.11892, 0.056556, -0.01223, 0.001034),
    14: (-19.0544, 0.005672, -0.13911, 0.44391, -0.55842, 0.35704, -0.12877, 0.02671, -0.00298, 0.000139),
    15: (-62.4216, -0.20752, 0.29302, -0.38882, 0.35266, -0.20661, 0.07528, -0.01629, 0.001913, -9.4e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.623, None),  # 1
    (1.7578, 0.8164, 1.55),
    (-19.0862, 0.0358, None),
    (5.4327, 0.2, 1.67),
    (2.644, 0.1457, None),  # 5
    (-22.2504, 0.2, 1.67),
    (-50.5046, 0.0324, None),
    (3.4774, 0.4447, 1.55),
    (3.2708, 0.6305, None),
    (-36.8882, 0.201, 1.61),  # 10
    (-32.9583, 0.9192, None),
    (-1.9681, 0.2081, 1.55),
    (-1.9354, 0.2479, None),
    (-2.0367, 0.4524, 1.67),
    (23.5034, 0.0506, None),  # 15
    (0.0, 0.12, 1.52),
    (0.0, 0.2455, None),  # 17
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
