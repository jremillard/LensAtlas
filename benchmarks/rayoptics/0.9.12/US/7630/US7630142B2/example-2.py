"""Zoom lens, 8 elements, 5.95 to 44.74 mm, f/2.78 to 4.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d8, d10, d15, d17
    1: (1.14, 21.44, 7.21, 4.48, 5.33),
    2: (14.02, 8.5, 0.87, 9.28, 6.91),
    3: (23.77, 1.08, 0.8, 11.96, 4.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.13511e-05, -1.0745e-08, 6.85102e-11, -1.05519e-13),
    5: (0.0, 0.000218566, -2.8294e-07, -2.24959e-08, 2.03799e-10),
    6: (0.0, -0.000258889, 3.14646e-06, -1.16884e-07, -2.20849e-10),
    11: (0.0, -6.941e-05, 1.1658e-06, -3.06814e-08, -1.22162e-11),
    12: (0.0, 2.59535e-05, 1.73196e-06, -5.05624e-08, 2.44892e-10),
    16: (0.0, -0.000124682, -3.73536e-06, 2.68726e-07, -3.36559e-09),
}  # fmt: skip


def rows(d4, d8, d10, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (34.215, 1.45, 1.8081),  # 1
        (22.187, 0.1, None),
        (19.116, 5.1, 1.58913),
        (-112.861, d4, None),
        (-20.825, 1.0, 1.8061),  # 5
        (7.45, 3.2, None),
        (21.082, 2.05, 1.92286),
        (204.903, d8, None),
        (0.0, 10.0, None),
        (0.0, d10, None),  # 10
        (11.707, 4.35, 1.58913),
        (-22.192, 0.2, None),
        (9.203, 4.44, 1.497),
        (-17.989, 0.97, 1.90366),
        (7.821, d15, None),  # 15
        (17.634, 2.0, 1.52542),
        (-61.206, d17, None),
        (0.0, 0.85, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.6, None),  # 21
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
