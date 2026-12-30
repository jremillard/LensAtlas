"""Zoom lens, 12 elements, 5.79 to 57.84 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d18, d22
    1: (0.7, 15.41, 4.51, 3.71),
    2: (7.44, 3.37, 10.11, 10.15),
    3: (19.61, 0.7, 21.73, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 0.00223084, 9.03224e-05, -2.4053e-06),
    18: (0.0, 0.00312782, 0.000141539, -7.20879e-07),
    19: (0.0, -0.000752833, 3.09722e-05, -8.48929e-07),
    20: (0.0, -0.000619692, 1.68655e-05, -5.22609e-07),
    22: (0.0, -0.000201934, 8.049e-07, -1.6688e-07),
}  # fmt: skip


def rows(d4, d10, d18, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (25.15, 0.8, 1.84666),  # 1
        (14.897, 1.0, None),
        (16.028, 3.0, 1.75857),
        (-256.02, d4, None),
        (48.374, 0.8, 1.883),  # 5
        (5.422, 2.51, None),
        (-19.832, 0.8, 1.60568),
        (17.117, 0.1, None),
        (10.173, 1.56, 1.92286),
        (35.484, d10, None),  # 10
        (0.0, 1.0, None),
        (10.253, 1.42, 1.8061),
        (37.017, 1.0, None),
        (9.091, 1.77, 1.69143),
        (-12.5, 0.7, 1.90477),  # 15
        (14.304, 0.96, None),
        (14.345, 1.2, 1.53048),
        (32.037, d18, None),
        (29.257, 1.2, 1.6028),
        (12.402, 0.48, None),  # 20
        (14.217, 2.4, 1.53048),
        (-22.239, d22, None),
        (-9.058, 0.8, 1.91448),
        (-10.24, 0.8, None),
        (0.0, 1.36, 1.5168),  # 25
        (0.0, 1.01, None),  # 26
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
