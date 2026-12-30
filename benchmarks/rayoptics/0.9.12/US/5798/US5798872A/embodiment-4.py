"""Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16
    1: (1.66003, 12.91317, 7.79779, 1.01693),
    2: (9.1296, 5.44359, 5.56715, 3.24758),
    3: (12.57108, 2.00212, 1.5, 7.31473),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00017097, -2.4272e-06, -4.2782e-08),
    11: (0.0, -0.00033609, -9.5814e-07, -7.9857e-08),
}  # fmt: skip


def rows(d2, d7, d10, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (32.2822, 3.0, 1.51633),  # 1
        (1315.9478, d2, None),
        (31.8864, 1.0, 1.7725),
        (5.643, 3.7918, None),
        (-28.1638, 1.0, 1.48749),  # 5
        (21.7561, 2.4, 1.80518),
        (-200.0, d7, None),
        (0.0, 1.0, None),
        (17.1706, 1.3, 1.51633),
        (17.847, d10, None),  # 10
        (7.2818, 3.7104, 1.6779),
        (-56.4418, 0.1319, None),
        (23.3804, 1.0, 1.84666),
        (6.5725, 0.8668, None),
        (21.4669, 2.2, 1.7725),  # 15
        (-20.1029, d16, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.1, 1.51633),
        (0.0, 4.22, 1.617),  # 20
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.1993, None),  # 23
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
