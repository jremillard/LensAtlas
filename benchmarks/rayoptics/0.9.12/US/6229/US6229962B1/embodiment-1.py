"""Zoom lens, 13 elements, 5.2 to 42 mm, f/2.3 to 3.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d14, d25
    1: (1.0, 28.87, 12.38, 12.121852),
    2: (20.07, 9.11, 5.21, 22.935274),
    3: (33.74, 0.45, 4.1, 28.076299),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 4.21874e-05, -2.70477e-07, 5.14683e-09, 5.67171e-11),
    16: (0.0, 4.23278e-05, 7.81284e-08, -1.07671e-09, 5.08632e-12),
}  # fmt: skip


def rows(d5, d11, d14, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (174.621, 2.85, 1.80518),  # 1
        (47.876, 7.5, 1.60311),
        (-207.117, 0.1, None),
        (45.137, 3.2, 1.79952),
        (130.28, d5, None),  # 5
        (58.028, 1.5, 1.7725),
        (10.05, 7.5, None),
        (-16.815, 1.01, 1.8044),
        (16.0, 0.3, None),
        (18.462, 4.5, 1.84666),  # 10
        (-31.513, d11, None),
        (0.0, 5.32, None),
        (-17.158, 1.0, 1.7725),
        (-33.394, d14, None),
        (22.156, 4.0, 1.56384),  # 15
        (-70.0, 0.1, None),
        (80.0, 4.0, 1.834),
        (-163.569, 0.1, None),
        (28.813, 1.5, 1.80518),
        (20.109, 4.1, None),  # 20
        (45.68, 2.0, 1.80518),
        (16.12, 6.22, 1.48749),
        (-23.619, 5.36, None),
        (30.405, 8.0, 1.60311),
        (38.267, d25, None),  # 25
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
