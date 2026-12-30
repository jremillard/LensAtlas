"""Zoom lens, 17 elements, 7.35 to 34.568 mm, f/2.75 to 3.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d12, d16, d24, d27
    1: (1.0, 11.25, 6.82, 4.618, 2.252),
    2: (6.115, 6.135, 2.251, 8.827, 2.612),
    3: (11.262, 0.988, 1.019, 10.512, 2.159),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.35429, -9.11747e-06, -6.29514e-08, 4.31692e-10, -2.93982e-12),
    7: (0.0, 9.05116e-05, -1.72172e-06, 2.31258e-08, -2.95845e-10),
    14: (-3.9491, 6.95288e-05, -5.39196e-06, 3.34741e-07, -8.93753e-09),
    17: (-1.05943, -6.869e-07, 9.45894e-07, -1.59002e-07, 1.20429e-09),
    20: (-2.10346, -5.0281e-05, 2.48786e-06, -2.4259e-08, 3.14395e-09),
    21: (-4.43306, 0.000105935, -2.411e-07, -1.3786e-07, 3.94068e-09),
    25: (-0.02729, 8.55632e-05, 2.14341e-06, -1.06558e-07, 1.59037e-09),
}  # fmt: skip


def rows(d6, d12, d16, d24, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (75.201, 1.2, 1.84666),  # 1
        (25.353, 2.261, 1.62041),
        (106.637, 0.1, None),
        (19.454, 0.04, 1.5194),
        (19.967, 2.753, 1.72916),  # 5
        (-144.88, d6, None),
        (-101.235, 0.04, 1.5194),
        (-159.978, 0.8, 1.834),
        (6.883, 2.324, None),
        (-12.356, 0.8, 1.48749),  # 10
        (9.176, 1.806, 1.80518),
        (564.525, d12, None),
        (0.0, 1.0, None),
        (17.798, 0.04, 1.5194),
        (17.361, 1.217, 1.48749),  # 15
        (106.313, d16, None),
        (8.66, 0.04, 1.5194),
        (9.6, 2.651, 1.48749),
        (-61.154, 0.1, None),
        (14.254, 2.704, 1.58913),  # 20
        (-12.07, 0.1, None),
        (-68.163, 2.13, 1.7725),
        (-7.65, 0.8, 1.8061),
        (5.772, d24, None),
        (12.018, 0.08, 1.5194),  # 25
        (11.29, 2.856, 1.48749),
        (-36.271, d27, None),
        (0.0, 0.927, 1.54892),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.5),  # 30
        (0.0, 0.99, None),  # 31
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
