"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.4536, -0.006274, -0.029049, 0.10051, -0.221, 0.29702, -0.25047, 0.12889, -0.036942, 0.0045238),
    3: (99.0, -0.0024153, 0.02959, -0.1064, 0.16338, -0.14482, 0.074027, -0.016751, -0.0010751, 0.00087701),
    4: (-19.2386, -0.10259, 0.31608, -0.9587, 1.8054, -2.2376, 1.8494, -0.97491, 0.29385, -0.038265),
    5: (-3.7801, -0.065833, 0.53611, -1.9478, 4.3724, -6.6585, 6.7852, -4.3585, 1.5796, -0.24483),
    6: (-2.3934, -0.032808, 0.26236, -0.96395, 2.3237, -3.888, 4.2661, -2.8733, 1.0715, -0.16887),
    7: (-38.9115, -0.0079845, 0.0060826, -0.11227, 0.35552, -0.69251, 0.83408, -0.60234, 0.23982, -0.040459),
    8: (6.6275, 0.036756, -0.22912, 0.43409, -0.91446, 1.2821, -1.3079, 0.85225, -0.28285, 0.032211),
    9: (99.0, 0.052419, -0.22188, 0.54607, -0.96446, 1.14, -0.96093, 0.54351, -0.17464, 0.023303),
    10: (-70.7158, 0.099372, -0.68507, 1.6339, -3.0088, 3.7197, -2.8442, 1.2524, -0.28211, 0.023845),
    11: (-99.0, -0.19546, 0.011651, 0.18003, -0.33942, 0.37407, -0.26609, 0.11171, -0.024543, 0.0021622),
    12: (0.5562, -0.41249, 0.85005, -0.76322, 0.40191, -0.14829, 0.044046, -0.010191, 0.0014959, -9.778e-05),
    13: (-92.1219, -0.28656, 0.64718, -0.70668, 0.45574, -0.18518, 0.046294, -0.0064961, 0.00041128, -4.7988e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (2.1197, 0.6912, 1.53),
    (-107.9792, 0.2047, None),
    (3.8319, 0.2, 1.61),
    (1.4262, 0.1316, None),  # 5
    (2.0333, 0.8, 1.53),
    (5.5172, 1.3463, None),
    (-5.3432, 0.2, 1.53),
    (-1000.0, 0.2503, None),
    (3.4027, 0.4481, 1.61),  # 10
    (7.4807, 0.1126, None),
    (-6.5695, 0.2, 1.53),
    (13.7096, 0.3787, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.8266, None),  # 15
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
print(json.dumps(out))
