"""Zoom lens, 11 elements, 1 to 7.6 mm, f/2.05 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.21, 2.15, 0.58, 0.41, 0.1135698),
    2: (1.39, 0.96, 0.28, 0.72, 0.09871332),
    3: (2.09, 0.27, 0.6, 0.4, 0.09850977),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.085416, -0.0633017, 0.00131009, -0.011463, -0.00431135),
    17: (-0.179415, 0.107052, -0.170166, 0.39095, -0.738947),
    19: (-0.551414, -0.0639075, 0.72134, -0.7826, -1.20795),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (11.6969, 0.1458, 1.80518),  # 1
        (3.1061, 0.75, 1.51633),
        (-7.316, 0.0417, None),
        (2.5628, 0.4792, 1.804),
        (8.76, d5, None),  # 5
        (-11.4642, 0.1042, 1.883),
        (0.906, 0.3063, None),
        (-1.4866, 0.1042, 1.51742),
        (1.1562, 0.375, 1.84666),
        (8.9788, d10, None),  # 10
        (0.0, 0.21, None),
        (1.2926, 0.5833, 1.58913),
        (47.7583, d13, None),
        (1.6104, 0.1042, 1.84666),
        (0.8966, 0.025, None),  # 15
        (0.9568, 0.75, 1.58913),
        (-2.5346, d17, None),
        (-3.8473, 0.1042, 1.8061),
        (3.2822, 0.4792, None),
        (0.0, 0.8333, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
