"""Zoom lens, 18 elements, 35.07 to 69.55 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d23, d26, d31
    1: (6.07, 19.79, 2.0, 8.5, 6.22, 39.902334),
    2: (25.38, 9.3, 4.81, 8.5, 3.41, 43.178566),
    3: (42.07, 3.0, 6.22, 8.5, 2.0, 47.554854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.62545e-06, 1.38556e-09, -4.84732e-12, 1.28283e-14),
    18: (0.0, -5.42597e-06, -7.14927e-09, 6.49543e-12, -2.45408e-14),
    27: (0.0, -4.10637e-06, 9.14858e-09, -3.78175e-11, 7.62259e-14),
}  # fmt: skip


def rows(d5, d14, d20, d23, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (490.28341, 3.04, 1.84666),  # 1
        (123.7407, 8.29, 1.60311),
        (-954.2183, 0.24, None),
        (63.10844, 6.76, 1.713),
        (112.09599, d5, None),  # 5
        (95.5149, 2.0, 1.804),
        (20.61594, 9.12, None),
        (-66.54321, 1.6, 1.83481),
        (61.08195, 0.24, None),
        (41.82334, 7.57, 1.834),  # 10
        (-44.46603, 2.37, None),
        (-28.14821, 1.44, 1.804),
        (-1279.86699, 2.94, 1.80518),
        (-75.68364, d14, None),
        (47.40352, 5.45, 1.58913),  # 15
        (-89.05641, 1.5, None),
        (0.0, 2.0, None),
        (52.34078, 7.89, 1.58313),
        (-29.56759, 2.1, 1.84666),
        (-49.27751, d20, None),  # 20
        (-77.94245, 2.45, 1.84666),
        (-38.0305, 1.28, 1.6968),
        (37.52523, d23, None),
        (-50.61456, 1.92, 1.84666),
        (-106.45206, 2.96, 1.804),  # 25
        (-53.71499, d26, None),
        (910.35226, 6.04, 1.497),
        (-31.29675, 0.25, None),
        (37.25611, 10.37, 1.497),
        (-34.41206, 2.0, 1.65412),  # 30
        (50.17749, d31, None),  # 31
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
