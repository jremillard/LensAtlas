"""Zoom lens, 15 elements, 22.5 to 215.01 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (1.5, 23.778, 5.0, 2.5, 30.09681),
    2: (27.727, 12.929, 0.731, 15.493, 40.99131),
    3: (47.883, 1.4, 0.717, 13.88, 58.98396),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    20: (0.0, 2.9375182e-05, -6.1263568e-08, 7.2651555e-10, 1.4884299e-11, -2.2214701e-13, 0.0, 0.0),
    25: (0.0, 5.9719107e-06, -1.5750654e-07, -7.6280738e-09, -1.8941169e-11, 1.2179777e-12, 1.9818816e-14, -3.5165979e-16),
    26: (0.0, 5.3641668e-05, 6.4473049e-07, -1.9461151e-08, -4.2546389e-11, 3.8972037e-12, 3.8043446e-14, -9.4934519e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (83.031, 0.9, 1.80518),  # 1
        (58.244, 8.632, 1.4931),
        (-578.162, 0.1, None),
        (50.487, 5.067, 1.4931),
        (130.665, d5, None),  # 5
        (54.141, 0.9, 1.691),
        (13.636, 6.568, None),
        (-43.963, 0.9, 1.7545),
        (68.381, 0.1, None),
        (22.995, 3.675, 1.75),  # 10
        (-76.156, 1.991, None),
        (-27.803, 0.9, 1.7545),
        (76.918, d13, None),
        (0.0, 0.1, None),
        (23.349, 2.694, 1.5168),  # 15
        (-109.602, 0.1, None),
        (17.126, 3.78, 1.48749),
        (54.839, 2.069, None),
        (1000.17, 0.96, 1.84666),
        (26.326, d20, None),  # 20
        (16.45, 3.458, 1.51742),
        (-41.645, 0.1, None),
        (107.729, 1.269, 1.80518),
        (-234.94, 0.678, None),
        (308.495, 0.9, 1.85),  # 25
        (19.631, 1.743, None),
        (34.18, 0.9, 1.6228),
        (28.353, d28, None),
        (27.227, 1.641, 1.85),
        (36.334, d30, None),  # 30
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
