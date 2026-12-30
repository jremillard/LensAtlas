"""Zoom lens, 7 elements, 6.011 to 17.991 mm, f/2.58 to 4.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d10, d11, d14, d16
    1: (0.78801, 9.39271, 11.1332, 2.19671, 4.12457),
    2: (4.80346, 5.38074, 5.78312, 8.56256, 3.11055),
    3: (8.70695, 1.47422, 1.48451, 14.78227, 1.18821),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.00052999, -2.1607e-05, 1.83e-07),
    8: (0.0, 0.0005805, -1.0603e-05, -7.5526e-07),
    12: (0.0, 5.1734e-05, 1.0455e-06, -3.4185e-08),
    14: (0.0, 0.00084429, 2.1473e-05, 7.3738e-07),
    15: (0.0, -6.2738e-05, 7.6642e-06, -2.0106e-07),
}  # fmt: skip


def rows(d6, d10, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.01, 1.0, 1.801),  # 1
        (9.9641, 2.9, None),
        (0.0, 12.0, 1.8061),
        (0.0, 0.3, None),
        (23.695, 3.54, 1.741),  # 5
        (-23.6475, d6, None),
        (-377.9014, 0.8, 1.8061),
        (6.4536, 0.7, None),
        (6.8913, 2.2, 1.7552),
        (16.1043, d10, None),  # 10
        (0.0, d11, None),
        (7.5543, 6.1695, 1.7432),
        (-13.0, 1.0, 1.84666),
        (13.1848, d14, None),
        (12.303, 1.8, 1.7432),  # 15
        (1061.3553, d16, None),
        (0.0, 1.9, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.3565, None),  # 20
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
