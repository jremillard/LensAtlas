"""Zoom lens, 10 elements, 5 to 15 mm, f/2.8 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d11, d18, d24
    1: (3.233, 13.31, 2.856, 2.371, 1.190144),
    2: (1.674, 4.79, 8.402, 6.904, 1.191189),
    3: (1.2, 0.7, 5.98, 13.89, 1.194185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00029414098, -2.4733506e-05, 8.7070898e-07, -1.2827015e-08),
    6: (0.0, 0.00020824187, -2.2777976e-05, 8.3844415e-07, -1.2745727e-08),
    18: (0.0, 0.00062307152, 4.2691528e-05, -3.8772774e-06, 0.0),
    19: (0.0, -0.00036121443, 3.7845288e-05, -5.4090483e-06, 3.8670552e-08),
    20: (0.0, 0.0014658788, -7.7179378e-06, -1.4042061e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (31.701, 0.9, 1.85),  # 1
        (8.647, 2.088, None),
        (0.0, 8.5, 1.84666),
        (0.0, d4, None),
        (-21.782, 1.1, 1.522),  # 5
        (11.586, 0.9, None),
        (14.073, 1.524, 1.80518),
        (358422.94, d8, None),
        (43.083, 2.062, 1.63854),
        (-9.18, 0.8, 1.84666),  # 10
        (-16.737, d11, None),
        (0.0, 0.722, None),
        (7.459, 1.978, 1.62041),
        (33.058, 1.044, None),
        (11.623, 3.032, 1.75),  # 15
        (-5.814, 0.01, 1.514),
        (-5.814, 1.357, 1.84506),
        (5.068, d18, None),
        (-18.602, 2.356, 1.522),
        (-5.401, 0.6, None),  # 20
        (0.0, 1.667, 1.5168),
        (0.0, 0.556, None),
        (0.0, 0.833, 1.5168),
        (0.0, d24, None),  # 24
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
