"""Zoom lens, 11 elements, 4.72 to 108.36 mm, f/2.67 to 7.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19, d21
    1: (0.3, 20.01, 2.76, 2.14, 6.96),
    2: (5.31, 11.37, 5.87, 3.74, 6.22),
    3: (14.82, 7.72, 8.57, 6.49, 4.14),
    4: (20.45, 2.8, 14.65, 8.25, 2.51),
    5: (26.2, 1.2, 12.29, 15.61, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00014, -4.21e-07, -1.31e-07, 0.0),
    9: (0.0, 0.00018, -7.58e-08, -1.31e-09, -2e-09),
    13: (0.0, -0.000203, 1.18e-05, -8.15e-07, 0.0),
    14: (0.0, 0.000289, 1.26e-05, -1.09e-06, 6.59e-09),
    20: (0.0, -1.26e-06, -4.38e-06, -1.03e-09, -1.06e-12),
    21: (0.0, -1.36e-08, 4.24e-07, -6.3e-07, 1.82e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (39.669, 0.9, 2.00069),  # 1
        (27.536, 3.0, 1.59282),
        (0.0, 0.1, None),
        (24.238, 2.1, 1.497),
        (61.917, d5, None),  # 5
        (31.742, 0.4, 1.883),
        (6.26, 3.55, None),
        (-9.961, 0.3, 1.7432),
        (26.421, 0.3, None),
        (15.468, 1.92, 1.94595),  # 10
        (0.0, d11, None),
        (0.0, 0.0, None),
        (6.865, 2.03, 1.58913),
        (2923.081, 1.15, None),
        (15.797, 0.4, 1.91082),  # 15
        (4.928, 2.9, 1.51633),
        (-12.135, d17, None),
        (-39.624, 0.6, 1.5254),
        (8.272, d19, None),
        (18.547, 2.1, 1.497),  # 20
        (-14.713, d21, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
