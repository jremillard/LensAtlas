"""Zoom lens, 11 elements, 4.56 to 104.69 mm, f/3.05 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d18, d20, d22
    1: (0.3, 19.0, 4.85, 2.03, 5.63),
    2: (6.2, 11.68, 8.79, 6.78, 3.5),
    3: (14.2, 8.8, 11.46, 8.43, 2.11),
    4: (20.2, 4.21, 19.7, 7.87, 0.6),
    5: (26.0, 1.2, 18.95, 9.09, 1.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 0.000606, -2.51e-05, 5.71e-07, 0.0),
    10: (0.0, 0.000633, -3.6e-05, 1.39e-06, -1.91e-08),
    14: (0.0, -0.000269, 4.44e-06, -9.03e-07, -1.64e-08),
    15: (0.0, 0.000118, 6.27e-06, -1.41e-06, 0.0),
    19: (0.0, -7.75e-05, 1.52e-08, 7.45e-07, 0.0),
    21: (0.0, -9.48e-05, 3.26e-05, 5.71e-11, 0.0),
    22: (0.0, 1.03e-06, 4.46e-05, -1.72e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (46.119, 0.9, 1.90366),  # 1
        (25.36, 0.3, None),
        (29.319, 2.55, 1.497),
        (0.0, 0.1, None),
        (21.488, 2.6, 1.59282),  # 5
        (154.577, d6, None),
        (31.089, 0.4, 1.883),
        (5.671, 3.2, None),
        (-7.867, 0.4, 1.76802),
        (79.913, 0.3, None),  # 10
        (18.811, 1.35, 1.94595),
        (-71.988, d12, None),
        (0.0, 0.0, None),
        (7.104, 2.01, 1.58313),
        (-146.825, 1.56, None),  # 15
        (20.368, 0.4, 1.91082),
        (5.13, 2.55, 1.51633),
        (-12.636, d18, None),
        (-30.222, 0.6, 1.5254),
        (14.203, d20, None),  # 20
        (25.573, 2.0, 1.497),
        (-13.12, d22, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, 0.37, None),  # 26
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
