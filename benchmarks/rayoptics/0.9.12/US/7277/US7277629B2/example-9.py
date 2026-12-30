"""Zoom lens, 13 elements, 5.847 to 29.235 mm, f/2.8 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d14, d21, d23, d27
    1: (1.0, 19.676, 7.347, 1.419, 2.037, 0.989373),
    2: (10.426, 10.27, 2.732, 5.671, 2.385, 0.988544),
    3: (19.656, 1.0, 1.04, 4.167, 5.592, 0.988746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.19853, -6.52478e-06, -7.50313e-09, -3.47208e-11, 4.04015e-14),
    6: (62.83109, 0.00011562, -8.97499e-07, 6.63622e-09, -2.86861e-11),
    12: (-2.48628, 0.000144484, -6.75823e-07, 4.55433e-09, -7.16329e-10),
}  # fmt: skip


def rows(d5, d10, d14, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (116.295, 2.0, 1.75677),  # 1
        (32.4, 3.617, 1.487),
        (90.213, 0.1, None),
        (21.604, 5.493, 1.57081),
        (-191.613, d5, None),  # 5
        (-117.926, 0.8, 1.80386),
        (8.531, 4.472, None),
        (-15.502, 0.8, 1.487),
        (18.007, 2.36, 1.847),
        (-78.902, d10, None),  # 10
        (0.0, 1.0, None),
        (10.432, 0.04, 1.5194),
        (9.434, 1.227, 1.54292),
        (16.887, d14, None),
        (22.01, 6.817, 1.487),  # 15
        (-18.362, 0.1, None),
        (23.596, 1.41, 1.69304),
        (184.808, 0.1, None),
        (11.785, 2.577, 1.487),
        (-14.867, 4.109, 1.84191),  # 20
        (8.572, d21, None),
        (10.3, 3.292, 1.74803),
        (29.834, d23, None),
        (0.0, 0.927, 1.54892),
        (0.0, 0.8, None),  # 25
        (0.0, 0.5, 1.5),
        (0.0, d27, None),  # 27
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
