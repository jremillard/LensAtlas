"""Zoom lens, 9 elements, 4.71 to 17.2 mm, f/3 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d10, d16, d22
    1: (22.19, 1.34, 1.121506),
    2: (4.1, 7.37, 1.105111),
    3: (0.8, 11.39, 1.082308),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.04787, 0.000893475, 9.83531e-06, 1.0924e-06, 1.30132e-07),
    13: (-24.3093, 0.000471249, 2.02216e-05, 9.59498e-07, 2.13765e-07),
    19: (-524460.0, -0.00159761, -5.35728e-06, 2.83552e-06, 8.20922e-08),
    20: (-3.79995, -0.00132477, -1.50934e-05, 2.37139e-06, 7.29888e-08),
}  # fmt: skip


def rows(d10, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (24.836, 4.8, 1.48749),  # 1
        (624.17, 0.15, None),
        (52.758, 1.0, 1.883),
        (9.454, 3.99, None),
        (0.0, 10.0, 1.7725),  # 5
        (0.0, 0.62, None),
        (-116.585, 0.6, 1.883),
        (11.497, 0.39, None),
        (11.586, 2.2, 1.84666),
        (96.006, d10, None),  # 10
        (0.0, 0.8, None),
        (6.26, 2.0, 1.6935),
        (-29.247, 0.4, None),
        (6.846, 1.6, 1.6935),
        (38.913, 0.5, 1.80518),  # 15
        (3.683, d16, None),
        (-19.887, 0.8, 1.5927),
        (253.579, 5.01, None),
        (-144.382, 2.0, 1.73077),
        (-8.877, 1.5, None),  # 20
        (0.0, 1.25, 1.51633),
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
