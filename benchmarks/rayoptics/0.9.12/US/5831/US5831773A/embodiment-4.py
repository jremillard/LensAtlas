"""Zoom lens, 11 elements, 0.94246 to 1.73881 mm, f/4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.047  # no value depends on it

POSITIONS = {  # object distance, d7, d20
    1: (1e10, 1.9838, 2.39241),
    2: (1e10, 0.51143, 3.04979),
    3: (1e10, 0.08804, 3.37849),
    4: (37.914, 2.06737, 2.392621),
    5: (57.6155, 0.56742, 3.049886),
    6: (67.4663, 0.1361, 3.378502),
    7: (10.1866, 2.25619, 2.395185),
    8: (10.1866, 0.78382, 3.055923),
    9: (10.1866, 0.36043, 3.386794),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9102, 0.029749, 0.0030909, 0.0084986, -0.0015111),
}  # fmt: skip


def rows(d7, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (5.6362, 0.1269, 1.79631),  # 1
        (0.9406, 1.0448, None),
        (228.8063, 0.1194, 1.796681),
        (1.4223, 0.3507, 1.51823),
        (3.0941, 0.0086, None),  # 5
        (2.1203, 0.3955, 1.804581),
        (-28.7191, d7, None),
        (1.6899, 0.2612, 1.51823),
        (-7.1217, 0.0075, None),
        (2.3294, 0.2239, 1.51823),  # 10
        (17.6869, 0.1119, None),
        (0.0, 0.1119, None),
        (-4.9166, 0.5224, 1.51823),
        (-0.8785, 0.2239, 1.79631),
        (13.0412, 0.0522, None),  # 15
        (-6.8986, 0.1493, 1.80384),
        (1.4222, 0.3433, 1.48749),
        (-1.418, 0.0075, None),
        (23.6471, 0.209, 1.5168),
        (-1.655, d20, None),  # 20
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
