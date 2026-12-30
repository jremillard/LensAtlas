"""Zoom lens, 14 elements, 4.25 to 62.41 mm, f/1.63 to 3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d12, d13, d18, d20
    1: (0.6, 41.65, 12.89, 2.33, 6.78),
    2: (23.92, 18.33, 3.4, 6.23, 12.37),
    3: (40.98, 1.27, 1.2, 11.51, 9.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 7.00154e-05, -9.56717e-07, 2.23446e-08, -2.19934e-10, 5.58216e-13),
    9: (0.0, 2.03014e-05, -1.73413e-06, 4.54113e-08, -5.93032e-10, 2.50946e-12),
    14: (0.0, -1.4278e-05, 1.4891e-08, 0.0, 0.0, 0.0),
    15: (0.0, 3.2134e-05, 1.87989e-08, 0.0, 0.0, 0.0),
    19: (0.0, 8.28574e-05, -6.70538e-07, 0.0, 0.0, 0.0),
    20: (0.0, 2.72604e-05, -6.70538e-07, 0.0, 0.0, 0.0),
    21: (0.0, 3.43371e-05, -6.70538e-07, 0.0, 0.0, 0.0),
    22: (0.0, 0.000210868, -1.28308e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d18, d20):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (74.305, 1.6, 2.001),  # 1
        (39.739, 9.8, 1.51633),
        (510.162, 0.25, None),
        (43.101, 6.7, 1.72916),
        (279.799, d5, None),  # 5
        (292.375, 1.0, 1.8515),
        (10.139, 6.5, None),
        (-35.627, 0.8, 1.63493),
        (24.038, 2.79, None),
        (-50.917, 1.0, 1.58313),  # 10
        (23.297, 4.0, 2.00069),
        (-54.268, d12, None),
        (0.0, d13, None),
        (16.043, 5.7, 1.8322),
        (-120.926, 1.87, None),  # 15
        (25.968, 1.0, 1.85478),
        (8.834, 4.4, 1.43875),
        (-37.9, d18, None),
        (-25.596, 1.0, 1.53071),
        (14.29, d20, None),  # 20
        (13.514, 4.3, 1.53071),
        (-44.164, 0.45, None),
        (66.275, 1.0, 1.85478),
        (9.67, 5.0, 1.7725),
        (-26.17, 1.9, None),  # 25
        (0.0, 1.66, 1.51633),
        (0.0, 1.1, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 29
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
