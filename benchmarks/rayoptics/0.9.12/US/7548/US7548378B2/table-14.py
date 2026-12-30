"""Zoom projection lens, 17 elements, 15.91 to 30.8 mm, f/2.29 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d15, d29, d33
    1: (1.28, 7.24, 22.98, 34.0, 0.4813475),
    2: (6.59, 4.63, 11.03, 43.24, 0.4813026),
    3: (4.08, 3.1, 0.79, 57.51, 0.4826121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-4.52661, 3.94013e-05, -1.12126e-07, 1.17922e-09, -7.11144e-12, 2.31674e-14),
}  # fmt: skip


def rows(d2, d11, d15, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (110.996, 2.2, 1.5168),  # 1
        (0.0, d2, None),
        (85.452, 2.0, 1.80139),
        (13.417, 5.85, None),
        (-29.237, 1.0, 2.0816),  # 5
        (251.865, 4.9, 1.71736),
        (-17.235, 1.2, None),
        (-13.573, 1.4, 1.8042),
        (-34.959, 0.2, None),
        (666.999, 2.67, 1.7495),  # 10
        (-38.78, d11, None),
        (-18.575, 1.4, 1.497),
        (-27.646, 0.2, None),
        (1305.713, 2.19, 1.54814),
        (-62.215, d15, None),  # 15
        (0.0, 3.46, 1.5924),
        (-38.412, 0.2, None),
        (33.346, 5.44, 1.497),
        (-34.334, 1.4, 1.7433),
        (-90.473, 5.15, None),  # 20
        (-31.96, 1.4, 1.7859),
        (-86.3, 9.75, None),
        (-61.115, 2.56, 1.71736),
        (-28.886, 0.2, None),
        (86.185, 1.4, 2.0816),  # 25
        (20.818, 5.21, 1.497),
        (-83.318, 0.2, None),
        (74.873, 2.24, 1.8042),
        (-460.23, d29, None),
        (-100.0, 3.0, 1.7725),  # 30
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d33, None),  # 33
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
