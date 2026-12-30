"""Zoom lens, 11 elements, 5.931 to 60.987 mm, f/2.8 to 3.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d20
    1: (0.96, 23.14, 5.11, 3.71, 7.72),
    2: (12.95, 10.29, 3.09, 4.52, 9.58),
    3: (22.13, 2.16, 0.85, 12.67, 3.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.272, 0.000164696, 5.95729e-06, 0.0),
    13: (4.704, 0.000252026, 5.36009e-06, 7.74646e-08),
    19: (-0.077, -0.000184173, -2.87066e-06, -1.53198e-07),
    20: (2.056, 0.00020438, 9.6648e-08, -2.09575e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (44.766, 1.15, 1.84666),  # 1
        (24.377, 5.76, 1.6968),
        (140.541, 0.1, None),
        (28.504, 3.36, 1.741),
        (81.346, d5, None),  # 5
        (54.614, 1.15, 1.816),
        (8.27, 4.64, None),
        (-35.87, 0.77, 1.72),
        (10.497, 2.88, 1.84666),
        (117.037, d10, None),  # 10
        (0.0, d11, None),
        (12.956, 1.73, 1.6935),
        (1112.783, 0.1, None),
        (8.935, 1.71, 1.816),
        (19.928, 0.77, 1.84666),  # 15
        (7.568, d16, None),
        (-16.047, 0.84, 1.80518),
        (291.528, 0.1, None),
        (14.993, 2.49, 1.6935),
        (-14.169, d20, None),  # 20
        (0.0, 3.5, 1.51633),
        (0.0, 1.0, None),  # 22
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
