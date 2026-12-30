"""Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d20, d22, d26
    1: (1.2377, 21.60317, 5.3148, 4.00252, 2.884623),
    2: (28.27772, 5.45968, 10.2998, 7.10437, 2.884515),
    3: (32.49665, 0.92619, 23.12899, 2.29346, 2.88435),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.4183, -5.7042e-07, -4.2712e-08),
    13: (-2.5666, -1.0676e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (114.8778, 1.3, 1.90366),  # 1
        (38.2532, 4.3, 1.49782),
        (-133.435, 0.1, None),
        (35.9463, 3.4, 1.748099),
        (267.7891, d5, None),  # 5
        (-70.6402, 1.0, 1.76684),
        (6.0499, 2.7, None),
        (-19.5115, 1.0, 1.816),
        (198.7346, 0.15, None),
        (17.1991, 2.0, 1.84666),  # 10
        (-60.3664, d11, None),
        (0.0, 0.5, None),
        (13.7985, 2.0, 1.58313),
        (-107.5899, 0.1, None),
        (7.3649, 2.4, 1.49782),  # 15
        (-122.8168, 1.197, None),
        (226.237, 1.0, 1.85026),
        (6.4401, 1.0, None),
        (442.8729, 1.5, 1.49782),
        (-12.2788, d20, None),  # 20
        (12.7102, 1.7, 1.49782),
        (52.8979, d22, None),
        (0.0, 1.65, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
