"""Zoom lens, 11 elements, 0.9196 to 1.73881 mm, f/4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.046  # no value depends on it

POSITIONS = {  # object distance, d7, d20
    1: (1e10, 1.81521, 2.37287),
    2: (1e10, 0.46257, 3.05814),
    3: (1e10, 0.07361, 3.40078),
    4: (37.9626, 1.88887, 2.373074),
    5: (57.6641, 0.51192, 3.058313),
    6: (67.5149, 0.11597, 3.400936),
    7: (6.1871, 2.17342, 2.379195),
    8: (6.1871, 0.82078, 3.072295),
    9: (6.1871, 0.43182, 3.420025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8424, 0.048266, 0.007638, 0.0089927, 0.0058172),
}  # fmt: skip


def rows(d7, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (3.8029, 0.1269, 1.804109),  # 1
        (0.9036, 1.0448, None),
        (-10.4928, 0.1194, 1.804109),
        (1.4383, 0.2985, 1.5168),
        (3.1359, 0.0515, None),  # 5
        (2.1875, 0.3881, 1.79504),
        (-12.3135, d7, None),
        (2.402, 0.2239, 1.58913),
        (-18.4623, 0.0075, None),
        (2.1872, 0.1642, 1.51823),  # 10
        (22.0176, 0.1119, None),
        (0.0, 0.1119, None),
        (20.0868, 0.6875, 1.5168),
        (-0.8727, 0.1791, 1.79631),
        (2.8511, 0.1045, None),  # 15
        (-3.7285, 0.194, 1.58913),
        (-1.4506, 0.0075, None),
        (4.6526, 0.097, 1.80384),
        (1.5765, 0.4104, 1.48749),
        (-1.493, d20, None),  # 20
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
