"""Zoom lens, 7 elements, 4.517 to 12.891 mm, f/2.73 to 4.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (14.10503, 2.53628, 0.92173),
    2: (3.87916, 6.24913, 2.00866),
    3: (1.5, 13.18371, 0.98271),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00074871, 1.6887e-05, -1.7692e-06),
    6: (0.0, -0.001176, 5.5788e-05, -2.4495e-05),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (68.183, 0.7, 1.7432),  # 1
        (5.2637, 2.0, None),
        (8.9627, 1.8, 1.84666),
        (15.6301, d4, None),
        (0.0, 1.2, None),  # 5
        (3.2578, 2.0, 1.7432),
        (2.7435, 0.6, None),
        (8.2026, 2.0, 1.762),
        (-3.5116, 0.65, 1.84666),
        (-34.7761, d10, None),  # 10
        (16.7864, 0.65, 1.84666),
        (9.4111, 1.8, 1.801),
        (-70.135, d13, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2107, None),  # 18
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
