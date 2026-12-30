"""Zoom lens, 9 elements, 5.97 to 16.89 mm, f/2.62 to 4.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (19.29, 3.13, 5.144, 1.000029),
    2: (7.42, 7.82, 5.618, 0.999561),
    3: (1.51, 19.07, 3.11, 1.000405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.0002955, -3.47013e-06, 2.75845e-07, -1.89585e-08, 5.22397e-10, -2.28012e-12, -1.63935e-13, 2.2889e-15),
    8: (0.0, -6.58062e-05, 1.14936e-08, -1.26545e-07, 3.79974e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000208131, 4.65854e-06, 2.28057e-07, -2.79019e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -4.28029e-06, 2.20357e-06, -7.52231e-08, 1.35906e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (28.58, 1.2, 1.7725),  # 1
        (8.268, 2.09, None),
        (29.59, 1.2, 1.8061),
        (9.261, 3.24, None),
        (17.404, 2.11, 1.76182),  # 5
        (501.306, d6, None),
        (0.0, 1.0, None),
        (9.217, 1.9, 1.834),
        (28.441, 1.09, None),
        (11.494, 1.45, 1.80518),  # 10
        (5.703, 3.28, 1.497),
        (-10.031, 0.8, 1.62004),
        (9.379, 0.44, None),
        (24.724, 1.85, 1.70154),
        (-26.923, d15, None),  # 15
        (20.386, 1.83, 1.58913),
        (220.476, d17, None),
        (0.0, 1.98, 1.5168),
        (0.0, d19, None),  # 19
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
