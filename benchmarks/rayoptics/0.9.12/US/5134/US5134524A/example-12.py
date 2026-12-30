"""Zoom lens, 11 elements, 1 to 5.55 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d23
    1: (0.14, 1.28, 0.85, 0.857393),
    2: (1.87, 0.55, 0.67, 1.041885),
    3: (2.89, 0.13, 1.13, 0.581325),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.03512, 0.03204, -0.07259),
}  # fmt: skip


def rows(d5, d10, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (10.107, 0.139, 1.80518),  # 1
        (3.716, 0.537, 1.51633),
        (-9.672, 0.021, None),
        (2.896, 0.354, 1.65844),
        (8.874, d5, None),  # 5
        (7.391, 0.086, 1.834),
        (0.783, 0.241, None),
        (-0.936, 0.086, 1.51823),
        (1.295, 0.247, 1.84666),
        (-4.058, d10, None),  # 10
        (0.0, 0.16, None),
        (1.588, 0.483, 1.58313),
        (-1.542, 0.055, None),
        (-1.373, 0.086, 1.80518),
        (-3.883, d15, None),  # 15
        (3.986, 0.086, 1.84666),
        (1.829, 0.078, None),
        (6.766, 0.258, 1.60311),
        (-2.113, 0.016, None),
        (1.784, 0.268, 1.51633),  # 20
        (0.0, 0.537, None),
        (0.0, 0.645, 1.51633),
        (0.0, d23, None),  # 23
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
