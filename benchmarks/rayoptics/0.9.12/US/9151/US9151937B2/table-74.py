"""Microscope objective for a close object, 14 elements, 23.92 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 11.5248  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.559, 7.43178e-07, 9.21714e-09, 5.34633e-12, 0.0),
    2: (-56.705, 1.26171e-05, -2.11058e-08, 1.11767e-11, 0.0),
    3: (-0.891, -4.74513e-07, -1.03632e-10, 4.27759e-13, 0.0),
    4: (-2.005, -2.95949e-07, 1.71592e-09, -1.02814e-12, 0.0),
    5: (0.0, 1.12076e-06, -3.15698e-09, -9.10021e-12, 0.0),
    6: (0.0, -1.68052e-06, -2.21792e-10, -7.11388e-12, 0.0),
    7: (-2.402, -2.97163e-07, -2.14703e-09, 5.48901e-12, 0.0),
    8: (-3.764, -7.20305e-07, -1.04316e-09, 3.58089e-12, 0.0),
    16: (-0.278, 9.99889e-07, -1.23318e-09, -5.2602e-13, 0.0),
    17: (-0.949, 6.09329e-08, -2.45917e-10, 8.84736e-16, 0.0),
    18: (3.43, 2.90794e-08, 5.65189e-10, -6.3963e-16, 0.0),
    19: (-2.16, -3.62571e-07, -3.42492e-09, -3.01979e-13, 0.0),
    20: (-0.38, 9.15647e-07, -7.3047e-09, -7.03078e-13, 0.0),
    21: (0.0, 1.54086e-06, 1.31932e-09, 6.29723e-16, 0.0),
    22: (-8.393, 1.48279e-07, 1.47956e-10, 2.41697e-13, -4.40436e-16),
    23: (0.0, -1.31114e-06, 1.09844e-09, -5.20796e-13, 1.481e-16),
    24: (-2.311, -2.41567e-05, 2.27044e-08, -4.28423e-11, -3.47983e-14),
    25: (0.0, -4.10895e-06, -3.67106e-09, -4.04819e-11, -2.16188e-17),
    26: (0.0, -1.11631e-06, 8.03468e-09, -1.0876e-11, 2.40056e-17),
    27: (-33.623, -2.66905e-05, 4.78713e-08, -7.55486e-11, 4.72095e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-22.22, 11.55, 1.53368),  # 1
    (-110.607, 0.8, None),
    (69.374, 9.96, 1.84666),
    (-55.648, 11.12, None),
    (-53.462, 3.04, 1.58364),  # 5
    (-1333.696, 0.3, None),
    (41.975, 11.11, 1.497),
    (-33.586, 6.66, None),
    (-93.239, 5.38, 1.618),
    (-21.843, 1.0, 1.72047),  # 10
    (39.981, 13.59, None),
    (0.0, 1.53, None),
    (-61.889, 1.0, 1.72047),
    (50.762, 5.24, 1.618),
    (-54.934, 0.1, None),  # 15
    (59.467, 7.14, 1.497),
    (-66.46, 0.1, None),
    (82.096, 7.55, 1.497),
    (-54.564, 3.09, None),
    (-64.204, 3.0, 1.58364),  # 20
    (444.592, 8.67, None),
    (71.214, 10.98, 1.6349),
    (-83.225, 28.34, None),
    (-67.867, 6.01, 1.53368),
    (-608.925, 5.07, None),  # 25
    (-29.94, 1.0, 1.53368),
    (92.925, 5.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 6.5, None),  # 29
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
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
print(json.dumps(out))
