"""Zoom lens, 11 elements, 1 to 10 mm, f/1.84 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20
    1: (0.17, 2.38, 1.49, 0.7980052),
    2: (1.95, 0.6, 0.55, 1.749871),
    3: (2.46, 0.1, 1.49, 0.8060619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.563, 0.01324, -0.001173, 0.01018, -0.003512),
    12: (-8.513, -0.00143, 0.009331, 0.0, 0.0),
    16: (0.03755, -0.01285, 0.007704, -0.005117, -0.005486),
}  # fmt: skip


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (11.777, 0.17, 1.92286),  # 1
        (4.095, 1.1, 1.78589),
        (-18.171, 0.04, None),
        (2.902, 0.55, 1.77248),
        (5.902, d5, None),  # 5
        (5.507, 0.12, 1.88299),
        (0.928, 0.48, None),
        (-1.147, 0.12, 1.66671),
        (1.478, 0.42, 1.84665),
        (-10.23, d10, None),  # 10
        (1.414, 0.61, 1.58312),
        (-4.268, 0.17, None),
        (0.0, 0.19, None),
        (1.643, 0.12, 1.92286),
        (1.107, d15, None),  # 15
        (1.953, 0.54, 1.58312),
        (-1.737, 0.12, 1.84665),
        (-3.539, 0.18, None),
        (0.0, 0.8, 1.51633),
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
