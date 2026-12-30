"""Zoom lens, 9 elements, 52.5 to 9.24 mm, f/2.33 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d10, d11, d19, d21
    1: (27.002, 1.5, 6.0, 6.0, 7.792307),
    2: (12.354, 16.148, 2.831, 9.169, 7.793701),
    3: (1.0, 27.501, 5.923, 6.077, 7.794075),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, 9.9482e-06, 3.5011e-07, -2.573e-08),
}  # fmt: skip


def rows(d4, d10, d11, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (31.373, 1.4, 1.84666),  # 1
        (20.225, 1.5, None),
        (21.797, 5.0, 1.713),
        (-452.802, d4, None),
        (39.628, 1.0, 1.7725),  # 5
        (12.918, 2.3, None),
        (-22.741, 1.0, 1.713),
        (15.777, 1.6, None),
        (20.289, 2.0, 1.84666),
        (182.158, d10, None),  # 10
        (0.0, d11, None),
        (25.108, 3.1, 1.713),
        (-326.952, 0.1, None),
        (12.621, 4.0, 1.7725),
        (46.124, 0.7, None),  # 15
        (-224.829, 2.8, 1.80518),
        (9.422, 1.5, None),
        (21.115, 3.1, 1.7725),
        (-31.457, d19, None),
        (0.0, 4.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
