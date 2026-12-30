"""Miniature camera lens, 8 elements, 3.87 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0849, -0.01021, 0.000156, -0.02476, 0.046719, -0.06323, 0.050875, -0.02463, 0.006544, -0.00071),
    2: (17.0372, -0.04336, -0.07642, 0.38243, -0.87075, 1.2059, -1.0456, 0.55314, -0.16328, 0.020678),
    3: (12.0435, -0.06776, 0.035593, 0.12883, -0.40684, 0.71265, -0.79996, 0.5573, -0.21964, 0.038002),
    4: (-24.2665, 0.011342, -0.20293, 0.76044, -2.7533, 6.3392, -8.7505, 7.1475, -3.2026, 0.61002),
    5: (-21.721, 0.052124, -0.2015, 0.54182, -2.5326, 6.7383, -9.931, 8.4157, -3.8655, 0.74631),
    6: (-2.3874, -0.00667, -0.1404, 0.9818, -3.9659, 8.9363, -11.664, 8.7375, -3.3938, 0.50335),
    7: (60.1533, -0.11043, 0.39284, -2.4423, 8.8718, -20.64, 30.488, -27.712, 14.199, -3.137),
    8: (61.163, -0.15655, -0.13655, 0.80244, -2.5103, 4.7938, -5.6995, 4.0425, -1.5125, 0.21522),
    9: (19.4726, -0.21678, 0.066112, -1.0063, 4.1476, -9.2524, 12.58, -10.452, 4.887, -0.99279),
    10: (-3.4129, -0.09738, -0.06891, -0.04278, 0.22541, -0.19444, -0.11425, 0.28311, -0.17179, 0.036635),
    11: (41.2476, -0.14236, 0.27179, -0.6178, 0.98656, -1.1632, 0.92566, -0.48395, 0.14936, -0.02001),
    12: (-3.8433, -0.17528, 0.16121, -0.19481, 0.22716, -0.19343, 0.089146, -0.01695, -0.00024, 0.000343),
    13: (29.9912, 0.016715, -0.11865, 0.029925, 0.051957, -0.05208, 0.015537, -0.00202, 0.000911, -0.00024),
    14: (-27.0591, -0.08513, 0.35131, -0.7885, 0.95724, -0.68705, 0.29965, -0.07813, 0.011228, -0.00069),
    15: (-1.1301, -0.1937, 0.069666, -0.04354, 0.071654, -0.04811, 0.016314, -0.00306, 0.000307, -1.3e-05),
    16: (-11.1367, -0.14917, 0.094648, -0.04806, 0.019376, -0.00593, 0.001261, -0.00017, 1.3e-05, -4.4e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8417, 0.66, 1.55),  # 1
    (8.7316, 0.1423, None),
    (10.8758, 0.235, 1.67),
    (4.9294, 0.0361, None),
    (3.678, 0.23, 1.67),  # 5
    (3.0781, 0.2142, None),
    (8.6658, 0.3801, 1.55),
    (-20.3615, 0.1171, None),
    (7.5415, 0.2558, 1.67),
    (6.7825, 0.1342, None),  # 10
    (8.7234, 0.2389, 1.67),
    (8.3889, 0.2328, None),
    (8.7145, 0.3947, 1.55),
    (-2.138, 0.3601, None),
    (-3.6085, 0.3026, 1.54),  # 15
    (1.7831, 0.2566, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5094, None),  # 18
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
