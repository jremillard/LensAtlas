"""Zoom lens, 11 elements, 0.91414 to 1.73881 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.046  # no value depends on it

POSITIONS = {  # object distance, d7, d20
    1: (1e10, 1.74515, 2.2438),
    2: (1e10, 0.44752, 2.91417),
    3: (1e10, 0.07438, 3.24936),
    4: (37.9782, 1.81738, 2.244037),
    5: (57.6797, 0.49591, 2.914346),
    6: (67.5305, 0.11592, 3.249488),
    7: (5.7991, 2.11455, 2.250889),
    8: (5.7991, 0.81693, 2.929959),
    9: (5.7991, 0.44379, 3.270804),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8838, 0.037725, 0.00087803, 0.013662, -0.0020955),
}  # fmt: skip


def rows(d7, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (4.8202, 0.1269, 1.79631),  # 1
        (0.9266, 1.0448, None),
        (1363.4381, 0.1194, 1.796681),
        (1.3637, 0.3731, 1.51823),
        (2.5259, 0.0455, None),  # 5
        (2.0454, 0.4104, 1.804581),
        (-36.5618, d7, None),
        (1.7254, 0.209, 1.58913),
        (-24.7731, 0.0075, None),
        (2.6185, 0.1642, 1.58913),  # 10
        (9.1768, 0.1119, None),
        (0.0, 0.1119, None),
        (9.2856, 0.597, 1.5168),
        (-0.8852, 0.2537, 1.79631),
        (7.3827, 0.0373, None),  # 15
        (-12.2771, 0.1306, 1.80384),
        (1.2824, 0.3731, 1.48749),
        (-1.4008, 0.0075, None),
        (-14.3429, 0.1642, 1.58913),
        (-1.9553, d20, None),  # 20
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
