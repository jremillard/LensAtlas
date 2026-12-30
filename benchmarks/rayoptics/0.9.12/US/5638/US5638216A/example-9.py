"""Zoom lens, 11 elements, 1 to 7.51 mm, f/1.7 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d23
    1: (0.11, 2.6, 0.67, 0.5697603),
    2: (0.81, 1.9, 0.44, 0.7932371),
    3: (2.46, 0.25, 1.03, 0.2001882),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0275955, -0.00829204, 0.00308326),
}  # fmt: skip


def rows(d5, d11, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (8.4167, 0.175, 1.80518),  # 1
        (3.2697, 0.6625, 1.62299),
        (-26.3164, 0.025, None),
        (2.7402, 0.4875, 1.6968),
        (7.2417, d5, None),  # 5
        (9.7829, 0.125, 1.7725),
        (0.9925, 0.3792, None),
        (-3.2264, 0.1, 1.6968),
        (1.551, 0.125, None),
        (1.751, 0.3125, 1.84666),  # 10
        (11.1848, d11, None),
        (0.0, 0.1875, None),
        (2.3717, 0.6625, 1.58313),
        (-2.7237, 0.2474, None),
        (-4.8652, 0.1125, 1.69895),  # 15
        (-809.5881, d16, None),
        (17.9351, 0.3206, 1.48749),
        (-4.6554, 0.0188, None),
        (1.9707, 0.125, 1.80518),
        (0.9722, 0.4335, 1.60311),  # 20
        (10.3091, 0.75, None),
        (0.0, 0.7462, 1.51633),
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
