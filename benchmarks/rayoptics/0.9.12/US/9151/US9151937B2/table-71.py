"""Microscope objective for a close object, 15 elements, 3.86 mm, magnification 3.53, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.19  # no value depends on it
DISTANCE = 1.4214  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.324, -0.000599284, -2.07443e-05, -5.78774e-08),
    2: (-8.453, -0.000306218, -6.2119e-07, -3.79375e-09),
    3: (-10.0, -2.32237e-05, -4.72804e-07, 1.21769e-08),
    4: (9.824, -9.50929e-05, 4.2129e-07, 1.39565e-08),
    5: (0.977, -1.41054e-06, -7.40956e-07, 9.05571e-09),
    6: (-1.674, -1.61992e-06, 3.89543e-07, 9.27075e-09),
    7: (4.822, -3.06329e-06, 5.40103e-07, 3.7002e-10),
    8: (0.187, 0.000104929, 2.3549e-07, 2.61993e-09),
    9: (1.884, 1.43703e-05, -1.78034e-07, 9.8809e-09),
    10: (-9.975, -0.000106112, 2.10535e-07, 3.08727e-09),
    15: (-0.105, -1.01308e-05, -9.94355e-08, 2.46319e-09),
    16: (-9.295, 5.21616e-05, 2.67714e-07, 8.32227e-10),
    21: (-0.825, -4.71738e-06, -1.19133e-07, 6.33286e-10),
    22: (-9.836, -2.62975e-05, -4.49742e-08, 5.50344e-10),
    23: (-1.187, -5.59393e-05, -2.19981e-07, -1.27378e-09),
    24: (-9.425, -3.4759e-06, -2.14126e-07, -4.68874e-10),
    25: (-10.0, -9.66569e-05, 9.71367e-07, -4.26857e-09),
    26: (-1.038, -0.000180783, 9.34922e-07, -2.73424e-09),
    27: (-0.796, 2.33856e-05, 1.1076e-06, -4.51672e-08),
    28: (0.564, -0.000312661, 2.54558e-07, -1.58646e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-33.708, 5.42, 1.85135),  # 1
    (30.549, 0.05, None),
    (32.705, 3.04, 1.53366),
    (-33.718, 0.05, None),
    (30.277, 5.37, 1.497),  # 5
    (-9.108, 1.92, None),
    (30.171, 4.74, 1.63484),
    (-20.083, 0.5, None),
    (-21.758, 0.5, 1.5836),
    (20.217, 0.31, None),  # 10
    (22.752, 5.35, 1.497),
    (-11.085, 0.5, 1.72047),
    (109.76, 1.33, None),
    (0.0, -1.02, None),
    (19.48, 3.8, 1.53366),  # 15
    (-36.243, 0.5, None),
    (-46.615, 2.73, 1.497),
    (-13.271, 1.29, 1.72047),
    (63.152, 10.17, 1.497),
    (-21.328, 5.57, None),  # 20
    (33.223, 2.86, 1.84666),
    (62.274, 10.12, None),
    (13.399, 6.98, 1.53366),
    (-44.297, 0.1, None),
    (23.82, 4.79, 1.53366),  # 25
    (5.404, 10.39, None),
    (-5.66, 2.59, 1.53366),
    (-57.346, 1.0, None),
    (0.0, 0.3, 1.51633),
    (0.0, 1.99, None),  # 30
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
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[18]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
radius, thickness, index = ROWS[20]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
radius, thickness, index = ROWS[24]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)], first=25))
radius, thickness, index = ROWS[26]
out["f_element15"] = focal_length(build([(radius, thickness, index), (ROWS[27][0], 0.0, None)], first=27))
print(json.dumps(out))
