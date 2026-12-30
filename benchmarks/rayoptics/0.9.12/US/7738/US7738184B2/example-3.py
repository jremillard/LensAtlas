"""Zoom lens, 13 elements, 9.17 to 17.72 mm, f/4.07 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d10, d23
    1: (21.99, 33.609039),
    2: (10.51, 41.169738),
    3: (2.26, 51.676047),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (92.742, 9.961e-06, -4.189e-09, 1.708e-12, 3.195e-15, -8.084e-18),
    2: (-1.312, -2.87e-07, 1.001e-08, -3.825e-11, 2.327e-13, -3.265e-15),
    3: (0.0, -8.405e-05, 4.895e-07, -4.181e-11, -4.41e-12, 0.0),
    4: (0.0, -5.25e-08, 8.808e-07, -2.746e-09, 2.641e-11, 0.0),
    19: (0.0, 4.839e-06, 8.16e-08, 2.152e-09, -5.264e-11, 0.0),
    20: (0.0, 8.345e-05, 1.723e-08, 2.143e-09, -6.931e-11, 0.0),
}  # fmt: skip


def rows(d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (266.41, 3.2, 1.5831),  # 1
        (11.68, 11.2, None),
        (110.34, 3.0, 1.5254),
        (100.84, 4.55, None),
        (317.85, 1.2, 1.6031),  # 5
        (19.56, 2.9, None),
        (-47.75, 1.1, 1.6031),
        (37.85, 0.2, None),
        (21.88, 4.5, 1.6398),
        (-68.08, d10, None),  # 10
        (0.0, 1.2, None),
        (17.27, 3.3, 1.575),
        (-18.41, 2.0, 1.4875),
        (428.68, 0.8, None),
        (24.83, 3.7, 1.5163),  # 15
        (-14.63, 1.2, 1.883),
        (11.31, 3.4, 1.4875),
        (-158.96, 0.2, None),
        (34.27, 4.3, 1.4964),
        (-16.14, 0.4, None),  # 20
        (-21.07, 1.0, 1.816),
        (47.87, 5.7, 1.4875),
        (-12.51, d23, None),  # 23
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
