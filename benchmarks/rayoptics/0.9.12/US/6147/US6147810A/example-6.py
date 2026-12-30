"""Zoom lens, 20 elements, 29.01 to 293.8 mm, f/3.71 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d15, d16, d22, d25, d33, d37, d38
    1: (1.0, 8.15, 11.01, 15.03, 1.3, 19.33, 1.95, 3.51, 42.04274),
    2: (24.53, 11.88, 6.03, 10.57, 6.0, 9.86, 2.52, 18.51, 42.00468),
    3: (49.47, 14.2, 1.04, 1.18, 10.71, 0.48, 7.63, 33.79, 41.97232),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -4.25847e-06, -1.01614e-08, -4.72845e-11),
    30: (0.0, 1.54192e-06, -9.35298e-10, -2.63002e-12),
}  # fmt: skip


def rows(d6, d8, d15, d16, d22, d25, d33, d37, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (183.319, 2.9, 1.846658),  # 1
        (88.512, 0.83, None),
        (93.306, 9.51, 1.5924),
        (-239.268, 0.15, None),
        (55.594, 5.49, 1.729157),  # 5
        (117.057, d6, None),
        (115.092, 1.5, 1.804),
        (20.275, d8, None),
        (-39.253, 1.76, 1.805181),
        (-31.927, 1.0, 1.882997),  # 10
        (86.386, 0.15, None),
        (49.417, 4.45, 1.84666),
        (-35.125, 0.08, None),
        (-35.387, 1.1, 1.882997),
        (111.411, d15, None),  # 15
        (0.0, d16, None),
        (0.0, 0.0, None),
        (51.158, 4.34, 1.603112),
        (-58.489, 0.15, None),
        (41.917, 6.96, 1.696797),  # 20
        (-21.065, 1.15, 2.02204),
        (-115.329, d22, None),
        (-83.13, 4.38, 1.84666),
        (-17.289, 1.1, 1.834807),
        (61.631, d25, None),  # 25
        (47.886, 1.5, 1.72825),
        (26.482, 7.17, 1.603112),
        (-85.988, 0.15, None),
        (188.993, 4.65, 1.51633),
        (-44.991, 0.15, None),  # 30
        (48.83, 7.4, 1.51633),
        (-30.259, 1.2, 1.901355),
        (-463.789, d33, None),
        (-230.987, 1.3, 1.772499),
        (28.265, 3.03, None),  # 35
        (36.311, 3.28, 1.846658),
        (80.886, d37, None),
        (0.0, d38, None),  # 38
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
