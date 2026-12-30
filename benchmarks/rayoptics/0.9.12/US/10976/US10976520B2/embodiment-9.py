"""Miniature camera lens, 8 elements, 4.07 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-80.4313, 0.017563, -0.041324, -0.01952, 0.16542, -0.25608, 0.20598, -0.094476, 0.02338, -0.002424),
    2: (99.0, 0.06407, -0.25446, 0.41175, -0.28507, -0.051954, 0.2507, -0.19187, 0.065962, -0.0088907),
    3: (-15.5167, 0.24539, -0.59378, 0.98806, -1.1066, 0.77081, -0.32883, 0.083689, -0.011675, 0.00068759),
    4: (-16.8985, 0.086771, -0.39914, 0.53065, -0.52486, 0.4332, -0.24432, 0.082229, -0.014794, 0.0010947),
    5: (-16.6838, 0.027897, -0.19911, 0.20658, -0.2172, 0.35813, -0.33432, 0.15355, -0.033558, 0.0027666),
    6: (85.6876, -0.093678, 0.11945, -0.24259, 0.38621, -0.3727, 0.20845, -0.06616, 0.011076, -0.00076106),
    7: (41.5711, -0.077141, 0.10345, -0.202, 0.24934, -0.14063, -0.03883, 0.10605, -0.05547, 0.0096295),
    8: (-17.004, 0.060144, -0.026193, -0.03612, 0.11705, -0.19787, 0.23364, -0.16637, 0.063737, -0.0099263),
    9: (-99.0, -0.058787, 0.081722, -0.19929, 0.36252, -0.42091, 0.29709, -0.12147, 0.026278, -0.0023223),
    10: (-2.117, -0.098595, 0.070185, -0.13628, 0.16146, -0.099811, 0.022202, 0.0072487, -0.0045608, 0.00062953),
    11: (-36.0219, 0.00072842, 0.074297, -0.21416, 0.24729, -0.19477, 0.10587, -0.037917, 0.0079247, -0.00071399),
    12: (99.0, 0.020322, -0.0077719, -0.037627, 0.021908, -0.0043083, 0.00011834, 6.1111e-05, -6.1696e-06, 9.6751e-08),
    13: (-26.4376, 0.16427, -0.31141, 0.30194, -0.2408, 0.13079, -0.044335, 0.0090703, -0.0010324, 5.0421e-05),
    14: (-80.3828, 0.093328, -0.10844, 0.030891, 0.001011, -0.0028962, 0.00086383, -0.00012891, 9.9902e-06, -3.1795e-07),
    15: (-6.3497, -0.20529, 0.060889, -0.003912, -0.00067825, -8.8509e-05, 7.8776e-05, -1.3477e-05, 9.8671e-07, -2.7306e-08),
    16: (-3.5946, -0.15343, 0.076234, -0.02684, 0.0069138, -0.0012654, 0.00015603, -1.208e-05, 5.2242e-07, -9.5248e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (26.872, 0.25, 1.64),  # 1
    (53.8641, 0.0525, None),
    (1.9669, 0.3639, 1.55),
    (1.88, 0.091, None),
    (2.1883, 0.5268, 1.55),  # 5
    (-14.0465, 0.0425, None),
    (9.0988, 0.3028, 1.67),
    (3.1188, 0.4389, None),
    (10.9609, 0.3684, 1.65),
    (9.5468, 0.2819, None),  # 10
    (5.3049, 0.4054, 1.55),
    (300.0, 0.195, None),
    (7.8136, 0.4005, 1.65),
    (5.0826, 0.1, None),
    (1.3794, 0.5196, 1.55),  # 15
    (1.0805, 0.2778, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6725, None),  # 18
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
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
