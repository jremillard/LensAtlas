"""Zoom lens for a video camera, 8 elements, 7.5 to 20.25 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.765, 9.663, 1.0003),
    2: (5.685, 1.231, 4.275, 1.0006),
    3: (9.592, 0.686, 0.913, 1.0005),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.00054755, 3.5175e-05, -7.512e-06),
    17: (0.0, 0.0007151, 2.7054e-06, 1.0865e-06),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (16.1628, 0.8746, 1.84666),  # 1
        (11.7181, 0.2, None),
        (12.1744, 3.7183, 1.6968),
        (312.3193, d4, None),
        (217.2879, 0.7, 1.6968),  # 5
        (7.8358, 1.2561, None),
        (-28.9059, 0.9997, 1.617),
        (10.206, d8, None),
        (11.2461, 1.9897, 1.84666),
        (43.9245, d10, None),  # 10
        (0.0, 0.8003, None),
        (36.2985, 2.499, 1.72),
        (-10.5487, 0.8211, None),
        (-4.2523, 0.8653, 1.80518),
        (-19.4341, 0.05, None),  # 15
        (43.8965, 3.2996, 1.6935),
        (-5.5041, 10.41, None),
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),  # 20
        (0.0, 0.45, 1.51633),
        (0.0, d22, None),  # 22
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
