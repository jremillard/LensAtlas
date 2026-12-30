"""Zoom lens, 8 elements, 5.97 to 16.88 mm, f/2.61 to 4.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (19.937, 2.091, 5.563, 1.017544),
    2: (8.1256, 8.138, 5.198, 1.026388),
    3: (1.653, 19.386, 3.061, 1.046135),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000411852, -7.53431e-06, 3.58811e-07, -2.36179e-08, 4.9707e-10, -3.39446e-13, -1.55371e-13, 1.33056e-15),
    8: (0.0, -0.000110542, -1.34623e-06, 6.33679e-08, -2.84499e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 5.47595e-05, 1.53645e-06, -4.2502e-08, -4.03161e-10, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -3.18733e-05, 3.50103e-06, -1.56928e-07, 3.11523e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (74.836, 1.2, 1.7587),  # 1
        (10.02, 1.22, None),
        (16.383, 1.2, 1.7433),
        (6.929, 3.34, None),
        (16.161, 2.49, 1.713),  # 5
        (-3217.674, d6, None),
        (0.0, 1.0, None),
        (8.898, 1.88, 1.7082),
        (65.034, 2.75, None),
        (12.017, 1.0, 1.8461),  # 10
        (5.087, 1.76, 1.4923),
        (9.649, 0.56, None),
        (58.829, 1.95, 1.5891),
        (-21.754, d14, None),
        (16.096, 1.77, 1.5891),  # 15
        (48.721, d16, None),
        (0.0, 3.33, 1.5168),
        (0.0, d18, None),  # 18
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
