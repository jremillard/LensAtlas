"""Zoom lens, 12 elements, 1 to 10 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d25
    1: (0.16, 5.45, 4.24, 0.73, 0.988191),
    2: (3.27, 2.34, 3.26, 1.71, 0.9912241),
    3: (5.34, 0.27, 4.24, 0.73, 0.9891129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.8578, -0.001261, -0.0001258, 0.0001587, -3.942e-05),
}  # fmt: skip


def rows(d5, d10, d15, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (15.795, 0.345, 1.80518),  # 1
        (6.848, 1.563, 1.60311),
        (-34.179, 0.036, None),
        (6.336, 0.781, 1.6968),
        (18.466, d5, None),  # 5
        (6.719, 0.163, 1.883),
        (1.886, 0.883, None),
        (-2.618, 0.163, 1.6968),
        (2.618, 0.527, 1.84666),
        (-28.311, d10, None),  # 10
        (36.586, 0.145, 1.60311),
        (2.965, 1.463, None),
        (0.0, 0.272, None),
        (7.23, 1.163, 1.58313),
        (-6.015, d15, None),  # 15
        (-19.888, 0.636, 1.48749),
        (-6.758, 0.027, None),
        (6.751, 0.2, 1.80518),
        (3.233, 1.163, 1.48749),
        (-7.636, d20, None),  # 20
        (5.161, 0.454, 1.48749),
        (22.483, 0.727, None),
        (0.0, 0.454, 1.51633),
        (0.0, 3.636, 1.60342),
        (0.0, d25, None),  # 25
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
