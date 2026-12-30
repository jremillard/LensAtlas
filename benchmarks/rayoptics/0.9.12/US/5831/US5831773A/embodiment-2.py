"""Zoom lens, 12 elements, 0.92706 to 1.73881 mm, f/3.6 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.046  # no value depends on it

POSITIONS = {  # object distance, d2, d9, d22
    1: (1e10, 0.68895, 1.66598, 2.30179),
    2: (1e10, 0.68895, 0.4274, 2.98884),
    3: (1e10, 0.68895, 0.07124, 3.33236),
    4: (27.9031, 0.77448, 1.66598, 2.302185),
    5: (42.6792, 0.74626, 0.4274, 2.989138),
    6: (50.0672, 0.73814, 0.07124, 3.332611),
    7: (7.9031, 0.94556, 1.66598, 2.306009),
    8: (12.8284, 0.86088, 0.4274, 2.992903),
    9: (15.2911, 0.83653, 0.07124, 3.336355),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8853, 0.022969, 0.0037781, -0.0045488, 0.00039783),
}  # fmt: skip


def rows(d2, d9, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (5.6625, 0.1269, 1.86994),  # 1
        (1.1067, d2, None),
        (3.2902, 0.1343, 1.79631),
        (1.8964, 0.2239, None),
        (5.7001, 0.1194, 1.840421),  # 5
        (1.1584, 0.4104, 1.51454),
        (2.4099, 0.0075, None),
        (1.7729, 0.3731, 1.804581),
        (-67.6085, d9, None),
        (1.7889, 0.2239, 1.51823),  # 10
        (-47.24, 0.0075, None),
        (1.7702, 0.1866, 1.51823),
        (7.3044, 0.1119, None),
        (0.0, 0.2598, None),
        (456.5432, 0.5224, 1.51454),  # 15
        (-0.8477, 0.0746, 1.79631),
        (6.4833, 0.0597, None),
        (-7.9453, 0.0746, 1.79504),
        (1.3662, 0.3731, 1.51823),
        (-1.36, 0.0075, None),  # 20
        (8.5095, 0.1716, 1.51823),
        (-2.0169, d22, None),  # 22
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
