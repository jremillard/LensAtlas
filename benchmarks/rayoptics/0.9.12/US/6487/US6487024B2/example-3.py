"""Zoom lens, 8 elements, 29 to 95 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d15, d16
    1: (1e10, 54.91392, 0.01434, 47.846645),
    2: (1e10, 22.32771, 7.57434, 59.186605),
    3: (1e10, 1.01192, 23.77434, 83.486455),
    4: (824.0186, 57.78748, 0.01434, 47.846641),
    5: (1454.0192, 23.99438, 7.57434, 59.186597),
    6: (2804.0206, 1.88911, 23.77434, 83.486462),
    7: (238.1086, 63.71392, 0.01434, 47.846604),
    8: (238.1086, 31.12771, 7.57434, 59.186482),
    9: (238.1086, 9.81192, 23.77434, 83.486011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.5761, -6.2039e-06, -3.9451e-09, -1.144e-11, -9.3679e-15),
}  # fmt: skip


def rows(d5, d15, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (376.1814, 2.0, 1.796681),  # 1
        (24.0, 0.2, 1.55307),
        (18.3464, 9.3, None),
        (37.7291, 5.7, 1.805182),
        (103.4122, d5, None),  # 5
        (70.0936, 3.0, 1.620409),
        (-109.7991, 0.1, None),
        (24.5279, 6.3, 1.620409),
        (-85.4655, 1.3, 1.834),
        (59.347, 2.3, None),  # 10
        (0.0, 1.7, None),
        (2829.7941, 11.3, 1.80384),
        (20.2692, 0.8, None),
        (26.3631, 4.8, 1.531721),
        (-38.6072, d15, None),  # 15
        (0.0, d16, None),  # 16
    ]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
out["magnification_6"] = magnification(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
out["magnification_7"] = magnification(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
out["magnification_8"] = magnification(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_9"] = focus(lens)
out["magnification_9"] = magnification(lens)
print(json.dumps(out))
