"""Zoom lens, 19 elements, 7.2601 to 74.74571 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d15, d20, d28, d35
    1: (1.22382, 44.41629, 18.02944, 1.56309, 2.0, -0.0002405955),
    2: (10.57521, 22.39761, 9.25134, 6.26309, 5.88418, -0.0005765484),
    3: (30.86112, 12.10735, 6.7523, 10.18795, 8.79568, -0.0008806856),
    4: (47.17255, 5.55, 3.90933, 14.94609, 11.11914, -0.001237377),
    5: (60.3306, 2.52402, 1.06282, 18.74913, 9.89434, -0.0009350802),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.908e-05, -4.7003e-08, 1.3039e-11),
    16: (0.0, -2.694e-05, -2.6991e-08, -4.185e-11),
    24: (0.0, 4.8837e-06, 4.0251e-08, 5.0375e-10),
}  # fmt: skip


def rows(d6, d14, d15, d20, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (125.4804, 2.6, 1.84666),  # 1
        (73.928, 0.6131, None),
        (82.0053, 7.1121, 1.497),
        (-2731.9228, 0.2, None),
        (73.7403, 6.0707, 1.6968),  # 5
        (689.0297, d6, None),
        (327.5056, 1.7, 1.7725),
        (14.261, 8.5253, None),
        (-89.412, 1.3, 1.7725),
        (38.2328, 0.2, 1.53508),  # 10
        (28.4986, 2.523, None),
        (47.5033, 1.179, 1.48749),
        (34.1694, 3.2934, 1.84666),
        (-324.6493, d14, None),
        (0.0, d15, None),  # 15
        (16.9572, 7.2692, 1.497),
        (452.64, 0.1, None),
        (136.4678, 1.101, 1.8061),
        (15.7221, 5.6961, 1.497),
        (-38.5697, d20, None),  # 20
        (58.4853, 3.0175, 1.84666),
        (-202.3168, 1.4952, 1.51633),
        (15.1757, 8.9786, None),
        (-49.4262, 5.1311, 1.497),
        (-19.2986, 0.15, None),  # 25
        (18.4543, 5.9364, 1.618),
        (-38.6487, 1.0, 1.84666),
        (76.9096, d28, None),
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),  # 30
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.24, None),
        (0.0, d35, None),  # 35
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
