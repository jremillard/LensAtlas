"""Zoom lens, 11 elements, 0.92129 to 1.73881 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.046  # no value depends on it

POSITIONS = {  # object distance, d7, d20
    1: (1e10, 1.72395, 2.18755),
    2: (1e10, 0.44207, 2.86615),
    3: (1e10, 0.07346, 3.20545),
    4: (37.9975, 1.79444, 2.187776),
    5: (57.699, 0.48929, 2.866314),
    6: (67.5498, 0.114, 3.205567),
    7: (6.4874, 2.05604, 2.193349),
    8: (6.4874, 0.77416, 2.879061),
    9: (6.4874, 0.40555, 3.222985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.849, 0.0449, 0.012657, 0.0062568, 0.0041917),
}  # fmt: skip


def rows(d7, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (3.8201, 0.1269, 1.804109),  # 1
        (0.9125, 1.0448, None),
        (-10.1311, 0.1194, 1.804109),
        (1.3851, 0.3358, 1.5168),
        (2.8698, 0.0666, None),  # 5
        (2.203, 0.3731, 1.79504),
        (-11.2006, d7, None),
        (1.6431, 0.209, 1.58913),
        (-20.2373, 0.0075, None),
        (2.7168, 0.1642, 1.58913),  # 10
        (6.9593, 0.1119, None),
        (0.0, 0.1119, None),
        (6.2858, 0.597, 1.5168),
        (-0.8644, 0.2537, 1.79631),
        (3.2636, 0.0522, None),  # 15
        (10.1484, 0.1306, 1.80384),
        (1.3198, 0.3731, 1.48749),
        (-1.4804, 0.0075, None),
        (-20.9301, 0.2015, 1.58913),
        (-2.108, d20, None),  # 20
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
