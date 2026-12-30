"""Microscope objective for a close object, 19 elements, 3.6 mm, magnification 3.54, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.18  # no value depends on it
DISTANCE = 1.2734  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-3.208, -0.000400276, -1.0779e-05, -1.87287e-08),
    2: (7.798, -0.000275758, 2.10308e-08, -1.33321e-08),
    3: (-18.91, -2.56423e-05, 8.98086e-08, -7.50836e-10),
    4: (4.218, -8.97703e-05, 6.3463e-09, 1.59473e-10),
    5: (2.825, 4.35005e-06, -3.43208e-07, 1.63947e-09),
    6: (-1.0, -2.5646e-06, 2.06882e-08, 5.97876e-10),
    7: (-1.0, -3.77951e-06, -6.33826e-09, 6.94696e-10),
    8: (-1.945, 3.71988e-06, -6.66431e-08, 2.51358e-09),
    9: (-18.446, -4.05634e-05, -2.46856e-07, 2.65735e-09),
    10: (-1.0, 1.06948e-06, 9.57333e-09, 3.53159e-11),
    11: (-1.0, 9.00548e-08, 1.08965e-08, 2.56428e-11),
    12: (-25.185, 1.20782e-05, 3.66535e-07, -1.92641e-09),
    13: (9.934, -5.5848e-06, 3.40383e-07, -7.89811e-10),
    14: (0.011, 6.84867e-05, 2.15623e-08, 3.28107e-09),
    15: (2.072, 1.58083e-05, 1.06906e-07, 3.45403e-09),
    16: (-5.656, -8.90526e-05, -2.43611e-07, 1.7151e-09),
    21: (0.012, -4.6035e-06, -1.00301e-07, 1.22359e-09),
    22: (-1157.205, 2.04437e-05, 1.78478e-07, 1.9641e-10),
    27: (0.32, -1.8928e-06, -5.8357e-08, 1.95523e-10),
    28: (-177.199, -1.76597e-05, -2.74436e-08, 1.63913e-10),
    29: (-1.424, -4.44964e-05, -1.14731e-07, -1.32031e-09),
    30: (-49.536, -3.58778e-06, -1.51652e-07, -4.21497e-10),
    31: (-11.097, -4.01806e-05, 5.78536e-07, -3.83048e-09),
    32: (-1.067, -5.14012e-05, 3.96589e-06, 5.12675e-10),
    33: (-84.746, -9.39725e-05, 2.40683e-06, 1.83664e-08),
    34: (-19.376, 0.000343366, 1.79039e-06, -6.6909e-09),
    35: (-5.308, 0.000275881, 2.51333e-07, 1.18669e-08),
    36: (-14.558, -0.000172642, 1.29748e-06, -2.49913e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-40.282, 4.79, 1.58364),  # 1
    (463.655, 0.15, None),
    (-56.383, 3.04, 1.53368),
    (-22.798, 0.05, None),
    (52.768, 3.31, 1.53368),  # 5
    (-30.496, 0.05, None),
    (99.502, 4.3, 1.53368),
    (-15.87, 0.05, None),
    (55.361, 2.56, 1.53368),
    (-40.687, 0.05, None),  # 10
    (-41.002, 0.7, 1.58364),
    (-132.635, 0.05, None),
    (-197.895, 2.52, 1.6349),
    (-19.02, 0.05, None),
    (-24.922, 0.7, 1.58364),  # 15
    (37.592, 0.05, None),
    (32.596, 6.26, 1.497),
    (-15.766, 0.7, 1.72047),
    (-483.885, 0.05, None),
    (0.0, 0.0, None),  # 20
    (31.326, 1.93, 1.53368),
    (336.567, 0.43, None),
    (129.51, 5.53, 1.497),
    (-16.383, 0.69, 1.72047),
    (44.942, 5.29, 1.497),  # 25
    (-28.775, 10.44, None),
    (43.477, 3.2, 1.84666),
    (108.1, 8.65, None),
    (13.858, 7.47, 1.53368),
    (-48.612, 1.07, None),  # 30
    (26.46, 6.21, 1.53368),
    (4.837, 7.57, None),
    (-354.887, 1.05, 1.53368),
    (-13.673, 1.18, None),
    (-10.332, 1.47, 1.53368),  # 35
    (10.221, 2.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 1.07, None),  # 38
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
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
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[20]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
radius, thickness, index = ROWS[24]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)], first=25))
radius, thickness, index = ROWS[26]
out["f_element15"] = focal_length(build([(radius, thickness, index), (ROWS[27][0], 0.0, None)], first=27))
radius, thickness, index = ROWS[28]
out["f_element16"] = focal_length(build([(radius, thickness, index), (ROWS[29][0], 0.0, None)], first=29))
radius, thickness, index = ROWS[30]
out["f_element17"] = focal_length(build([(radius, thickness, index), (ROWS[31][0], 0.0, None)], first=31))
radius, thickness, index = ROWS[32]
out["f_element18"] = focal_length(build([(radius, thickness, index), (ROWS[33][0], 0.0, None)], first=33))
radius, thickness, index = ROWS[34]
out["f_element19"] = focal_length(build([(radius, thickness, index), (ROWS[35][0], 0.0, None)], first=35))
print(json.dumps(out))
