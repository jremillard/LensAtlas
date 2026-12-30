"""Zoom lens, 13 elements, 1 to 5.72 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d28
    1: (0.075, 1.324, 1.412, 0.177, 0.115985),
    2: (2.322, 0.548, 0.569, 1.02, 0.116688),
    3: (2.711, 0.215, 0.208, 1.382, 0.115652),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.002913, -0.0004691, -9.809e-06),
    14: (0.0, 0.0334, 0.005166, 0.01111),
    18: (0.0, 0.02596, 0.006554, 0.01146),
}  # fmt: skip


def rows(d6, d11, d12, d18, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (8.178, 0.66, 1.60311),  # 1
        (-7.584, 0.03, None),
        (-9.307, 0.27, 1.58349),
        (5.377, 0.03, None),
        (3.125, 0.78, 1.49171),  # 5
        (-14.861, d6, None),
        (7.882, 0.11, 1.7725),
        (1.54, 0.31, None),
        (-1.642, 0.09, 1.6968),
        (2.137, 0.28, 1.84665),  # 10
        (-19.496, d11, None),
        (0.0, d12, None),
        (5.775, 0.28, 1.49171),
        (-7.014, 0.01, None),
        (2.005, 0.51, 1.60311),  # 15
        (-3.179, 0.01, None),
        (9.057, 0.13, 1.58349),
        (1.992, d18, None),
        (1.055, 0.38, 1.62299),
        (1.778, 0.24, None),  # 20
        (3.988, 0.12, 1.84665),
        (0.882, 0.27, None),
        (3.742, 0.32, 1.60311),
        (-15.322, 0.01, None),
        (1.735, 0.31, 1.7725),  # 25
        (-10.003, 0.35, None),
        (0.0, 0.53, 1.51633),
        (0.0, d28, None),  # 28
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
