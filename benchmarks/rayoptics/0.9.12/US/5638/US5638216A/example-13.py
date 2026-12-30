"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.8 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d20
    1: (0.14, 2.48, 1.06, 1.39, 0.1790502),
    2: (1.53, 1.08, 0.55, 1.91, 0.1793454),
    3: (2.35, 0.26, 1.06, 1.39, 0.1853711),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.9673, -0.045657, -0.011328, -0.012529, 0.0037822),
    18: (-0.12148, -0.0042022, -0.01584, -0.01938, -0.0036156),
}  # fmt: skip


def rows(d5, d11, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (6.723, 0.2037, 1.80518),  # 1
        (3.4459, 1.1296, 1.60311),
        (-91.4821, 0.037, None),
        (2.9278, 0.5926, 1.6968),
        (8.0833, d5, None),  # 5
        (5.4613, 0.0926, 1.7725),
        (1.0525, 0.5123, None),
        (-1.9518, 0.0926, 1.6968),
        (1.6605, 0.2037, None),
        (2.187, 0.2778, 1.84666),  # 10
        (13.473, d11, None),
        (0.0, 0.2037, None),
        (2.5325, 0.5, 1.58313),
        (-5.507, d14, None),
        (2.587, 0.0926, 1.84666),  # 15
        (1.2129, 0.0574, None),
        (1.395, 0.6852, 1.58313),
        (-2.5629, d18, None),
        (0.0, 0.9815, 1.51633),
        (0.0, d20, None),  # 20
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
