"""Zoom lens, 12 elements, 6.45 to 42.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22, d28
    1: (0.6, 14.464, 10.584, 5.72, 4.602, 0.618669),
    2: (7.649, 7.415, 4.142, 8.03, 8.734, 0.601513),
    3: (13.664, 1.4, 0.7, 9.674, 10.532, 0.609856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -6.0073e-05, -1.4332e-08, 8.5157e-09, -1.4004e-10, 0.0),
    20: (0.0, 0.00035166, 3.4738e-06, -1.014e-07, 4.3485e-09, 0.0),
    21: (0.0, -0.00069354, 2.0358e-05, -1.7727e-06, 6.036e-08, 0.0),
    22: (0.0, -0.0012663, 3.6253e-05, -3.1072e-06, 1.1679e-07, 0.0),
    23: (0.0, -0.00091694, 1.9851e-05, -6.3239e-06, 4.1531e-07, -5.3338e-09),
    24: (0.0, -0.0012887, -2.3379e-05, -2.0835e-06, 2.765e-07, -1.9095e-09),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (101.004, 0.6, 1.84666),  # 1
        (18.104, 1.97, None),
        (0.0, 12.13, 1.90366),
        (0.0, 0.2, None),
        (65.254, 1.71, 1.48749),  # 5
        (-29.601, 0.2, None),
        (21.916, 1.79, 1.72916),
        (-105.352, d8, None),
        (-177.704, 0.55, 1.883),
        (9.761, 1.26, None),  # 10
        (-12.449, 0.5, 1.7725),
        (11.287, 1.32, 1.92286),
        (-112.344, d13, None),
        (0.0, 0.6, None),
        (15.772, 1.46, 1.58913),  # 15
        (-295.041, d16, None),
        (8.936, 2.04, 1.48749),
        (21.411, 2.94, 1.7552),
        (7.06, 3.53, 1.48749),
        (-28.046, d20, None),  # 20
        (11.805, 1.85, 1.607),
        (6.225, d22, None),
        (8.884, 1.69, 1.53175),
        (26.536, 0.2, None),
        (0.0, 1.48, 1.51633),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),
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
