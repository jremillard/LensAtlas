"""Miniature camera lens, 7 elements, 5.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.01, -0.00861, 0.00854, -0.03784, 0.072084, -0.08163, 0.05509, -0.02181, 0.004643, -0.00041),
    3: (-13.475, -0.02765, 0.24459, -0.50489, 0.60039, -0.44705, 0.20748, -0.05715, 0.008303, -0.00046),
    4: (6.8727, -0.05621, 0.16742, -0.2593, 0.17461, 0.025473, -0.14701, 0.11574, -0.04001, 0.0053),
    5: (0.2324, 0.012647, 0.23894, -1.5184, 4.3063, -6.7329, 6.1278, -3.2301, 0.91371, -0.10727),
    6: (99.0, 0.13363, 0.38622, -2.5223, 7.2998, -11.717, 11.114, -6.1868, 1.87, -0.23735),
    7: (90.0836, 0.13486, 0.79411, -4.4067, 13.129, -23.388, 25.608, -16.853, 6.1259, -0.94789),
    8: (8.8556, 0.06102, 0.60709, -2.9545, 8.3641, -14.786, 16.407, -11.064, 4.1398, -0.65919),
    9: (-1.3743, -0.02072, -0.05768, 0.59529, -2.2614, 4.8726, -6.4716, 5.2053, -2.3274, 0.44338),
    10: (-99.0, -0.19245, -0.0733, -0.44026, 2.6567, -8.0664, 14.128, -14.427, 7.9557, -1.8119),
    11: (-54.1731, -0.12769, 0.079888, -0.67678, 2.4095, -4.7609, 5.8334, -4.3077, 1.7633, -0.30635),
    12: (0.0858, 0.2173, -0.61857, 1.3125, -1.9778, 1.9436, -1.1922, 0.43642, -0.08675, 0.007187),
    13: (15.1686, -0.02095, 0.19435, -0.21951, -0.03522, 0.2047, -0.15522, 0.055945, -0.01017, 0.000753),
    14: (58.3066, -0.32413, 0.7575, -1.0204, 0.8186, -0.41752, 0.13764, -0.0284, 0.003333, -0.00017),
    15: (62.8922, -0.30635, 0.46822, -0.5417, 0.4111, -0.20224, 0.063541, -0.01224, 0.001318, -6.1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7195, None),  # 1
    (1.8649, 1.0472, 1.55),
    (-8.9591, 0.03, None),
    (6.1439, 0.2, 1.67),
    (2.9354, 0.1384, None),  # 5
    (-23.3606, 0.2258, 1.67),
    (-21.8541, 0.03, None),
    (4.5026, 0.4121, 1.55),
    (2.5655, 0.6488, None),
    (27.8668, 0.2, 1.61),  # 10
    (11.0702, 1.0759, None),
    (-2.0129, 0.2, 1.55),
    (-7.9235, 0.0368, None),
    (15.6247, 0.5785, 1.67),
    (16.6983, 0.0787, None),  # 15
    (0.0, 0.12, 1.52),
    (0.0, 0.3778, None),  # 17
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
