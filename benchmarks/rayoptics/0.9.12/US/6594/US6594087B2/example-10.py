"""Zoom lens, 18 elements, 7.26 to 74.753 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d17, d20, d25, d28, d33
    1: (1.64787, 44.72174, 18.91464, 1.84897, 8.28264, 4.71029),
    2: (10.58883, 22.79418, 11.56777, 8.03143, 8.78214, 5.3752),
    3: (30.04822, 11.48117, 8.33111, 11.95783, 6.8804, 6.58719),
    4: (47.1187, 5.95085, 5.33947, 16.1382, 5.85483, 6.42403),
    5: (58.44456, 3.03382, 1.07479, 22.70498, 5.87377, 4.10299),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.806e-05, -1.5653e-08, -3.1402e-10),
    21: (0.0, -1.935e-05, 8.1535e-09, -1.1537e-10),
    29: (0.0, -1.4723e-05, -4.3194e-09, 1.8719e-10),
}  # fmt: skip


def rows(d6, d17, d20, d25, d28, d33):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (127.5747, 2.6, 1.84666),  # 1
        (76.5681, 0.6108, None),
        (87.0503, 6.7061, 1.497),
        (-906.1216, 0.2, None),
        (65.5756, 5.1656, 1.6968),  # 5
        (257.9868, d6, None),
        (-841.743, 1.7, 1.7725),
        (20.7672, 0.1181, 1.53508),
        (17.4318, 8.3674, None),
        (-69.0347, 1.3, 1.7725),  # 10
        (50.8067, 3.579, None),
        (-34.9364, 1.2, 1.48749),
        (-206.9525, 0.7359, None),
        (131.5379, 2.9312, 1.68893),
        (-65.1273, 0.2838, None),  # 15
        (446.1597, 3.4504, 1.84666),
        (-111.5214, d17, None),
        (-89.0223, 1.2751, 1.734),
        (-5156.0079, 1.0546, None),
        (0.0, d20, None),  # 20
        (20.4978, 5.4824, 1.497),
        (-55.0155, 0.4103, None),
        (42.1503, 1.101, 1.8061),
        (14.0853, 5.1806, 1.497),
        (-75.3872, d25, None),  # 25
        (-29.7893, 0.9, 1.51633),
        (14.3985, 3.2881, 1.84666),
        (28.0747, d28, None),
        (117.1492, 4.3053, 1.497),
        (-21.7875, 0.15, None),  # 30
        (78.2931, 5.0168, 1.618),
        (-14.1145, 1.0, 1.84666),
        (-50.2289, d33, None),
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),  # 35
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.24, None),  # 39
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
