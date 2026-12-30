"""Wide-angle lens, 7 elements, 1.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.098  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-24.9266, 0.27658, -0.32617, 0.28764, -0.17638, 0.069181, -0.015568, 0.0015116, 0.0, 0.0),
    2: (-5.7858, 0.90502, -1.4476, 2.0548, -2.103, 1.2957, -0.59751, 0.18188, 0.0, 0.0),
    3: (1.7748, 0.20015, -0.57328, 0.87122, -0.37176, -1.489, 2.2984, -1.1146, 0.0, 0.0),
    4: (5.9324, 0.17228, 0.065664, -1.7065, 22.706, -109.43, 252.92, -220.46, 0.0, 0.0),
    6: (1.6584, 0.071806, -0.64812, 10.255, -103.82, 606.17, -2090.6, 3951.1, -3414.2, 637.18),
    7: (4.1409, -0.72069, 3.4771, -21.355, 83.961, -211.29, 336.37, -302.77, 107.35, 12.649),
    8: (12.8922, -1.1088, 5.6127, -38.777, 175.98, -534.98, 1085.3, -1380.6, 985.43, -299.05),
    9: (99.0, -0.82444, 6.5687, -38.455, 132.86, -281.61, 370.64, -291.54, 123.35, -20.961),
    10: (-95.1221, -0.53862, 6.8378, -41.168, 140.2, -292.2, 381.39, -304.57, 136.36, -26.305),
    11: (1.6474, -0.052492, 1.3169, -7.4091, 21.474, -36.778, 38.506, -24.316, 8.5934, -1.3273),
    12: (-32.8574, -0.025667, 0.35145, -2.4985, 8.431, -15.417, 16.391, -10.125, 3.3676, -0.46767),
    13: (-0.2371, -0.37907, 1.9507, -5.4068, 10.447, -13.183, 10.713, -5.3665, 1.4952, -0.17625),
    14: (-7.3883, -0.38418, 0.51483, -0.75228, 0.87309, -0.73622, 0.41007, -0.14015, 0.026836, -0.0022387),
    15: (-3.1204, -0.23637, 0.23545, -0.17895, 0.096042, -0.03568, 0.0089241, -0.0014268, 0.0001311, -5.2495e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.9869, 0.3633, 1.54),  # 1
    (10.6286, 0.1793, None),
    (1.5894, 0.456, 1.64),
    (2.346, 0.1914, None),
    (0.0, 0.024, None),  # 5
    (2.9032, 0.7562, 1.55),
    (-1.8209, 0.0552, None),
    (-4.3912, 0.24, 1.67),
    (-50.0, 0.047, None),
    (-5.183, 0.2693, 1.55),  # 10
    (-5.9796, 0.06, None),
    (-7.8248, 0.561, 1.55),
    (-1.3056, 0.1524, None),
    (1.0044, 0.4181, 1.54),
    (0.6445, 0.5362, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5268, None),  # 17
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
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
