"""Zoom lens for a digital camera, 13 elements, 9.16747 to 68.9613 mm, f/2.91 to 4.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d19, d22, d24, d28
    1: (1e10, 2.0, 24.16348, 7.98471, 2.39407, 4.59594, 1.5033),
    2: (1e10, 17.94592, 9.87549, 2.81134, 15.56902, 4.59594, 1.487),
    3: (1e10, 29.72195, 2.05, 1.24433, 25.47698, 4.59594, 1.5581),
    4: (412.899, 2.0, 24.16348, 7.98471, 2.00194, 4.98807, 1.5033),
    5: (403.256, 17.94592, 9.87549, 2.81134, 12.70436, 7.4606, 1.487),
    6: (390.893, 29.72195, 2.05, 1.24433, 13.24753, 16.82539, 1.5582),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 1.8831e-05, -1.4997e-06, 4.8556e-08, -7.036e-10),
}  # fmt: skip


def rows(d5, d12, d19, d22, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (65.2443, 1.3, 1.84666),  # 1
        (38.0484, 3.9497, 1.72916),
        (741.0816, 0.1, None),
        (42.9103, 2.6091, 1.497),
        (131.1686, d5, None),  # 5
        (115.4539, 1.2, 1.804),
        (9.5044, 3.8515, None),
        (-33.008, 0.9, 1.757),
        (15.6335, 1.9495, 1.84666),
        (41.6939, 0.4744, None),  # 10
        (19.6682, 2.0045, 1.84666),
        (55.7797, d12, None),
        (0.0, 0.5, None),
        (23.2401, 2.8679, 1.497),
        (-27.1245, 0.7777, None),  # 15
        (12.3243, 5.5, 1.7725),
        (31.6608, 0.7007, None),
        (-47.5984, 0.9, 1.72151),
        (10.3567, d19, None),
        (16.9393, 0.9, 1.83481),  # 20
        (9.1091, 5.7413, 1.58313),
        (-33.9323, d22, None),
        (21.5918, 2.9734, 1.48749),
        (-896.4692, d24, None),
        (0.0, 2.76, 1.51633),  # 25
        (0.0, 2.0, None),
        (0.0, 0.5, 1.51633),
        (0.0, d28, None),  # 28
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
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
