"""Zoom lens, 11 elements, 0.93696 to 1.73881 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.047  # no value depends on it

POSITIONS = {  # object distance, d2, d7, d20
    1: (1e10, 1.05048, 1.74511, 2.21574),
    2: (1e10, 1.05048, 0.44748, 2.88611),
    3: (1e10, 1.05048, 0.07435, 3.22128),
    4: (28.0434, 1.12169, 1.74511, 2.216192),
    5: (42.817, 1.09819, 0.44748, 2.88651),
    6: (50.2051, 1.09144, 0.07435, 3.221642),
    7: (8.0404, 1.26412, 1.74511, 2.220005),
    8: (12.9658, 1.19362, 0.44748, 2.890252),
    9: (15.4284, 1.17335, 0.07435, 3.22537),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8856, 0.03728, 0.0018373, 0.010664, -0.00076614),
}  # fmt: skip


def rows(d2, d7, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (4.8648, 0.1269, 1.79631),  # 1
        (0.9283, d2, None),
        (-2159.1581, 0.1194, 1.796681),
        (1.3396, 0.3731, 1.51823),
        (2.6202, 0.0455, None),  # 5
        (2.0352, 0.4104, 1.804581),
        (-47.4379, d7, None),
        (1.6846, 0.209, 1.58913),
        (-26.3986, 0.0075, None),
        (2.5164, 0.1642, 1.58913),  # 10
        (9.0428, 0.1119, None),
        (0.0, 0.1119, None),
        (10.0147, 0.597, 1.5168),
        (-0.8765, 0.2537, 1.79631),
        (6.2563, 0.0373, None),  # 15
        (-9.245, 0.1306, 1.80384),
        (1.2903, 0.3731, 1.48749),
        (-1.4625, 0.0075, None),
        (-243.0795, 0.1642, 1.58913),
        (-1.977, d20, None),  # 20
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


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_9"] = focus(lens)
print(json.dumps(out))
