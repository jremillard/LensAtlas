"""Zoom lens, 8 elements, 39.299 to 110.993 mm, f/4.76 to 10.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15
    1: (13.14, 9.28341),
    2: (5.66, 36.20429),
    3: (2.11, 72.30549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.015, -0.000111124, -8.20145e-07, 4.07899e-09, -2.21819e-10, 2.41621e-12),
    9: (309.033, 6.65118e-05, 1.75447e-07, 1.25145e-08, -1.87071e-10, 1.25257e-12),
}  # fmt: skip


def rows(d8, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (700.0, 1.26, 1.7),  # 1
        (46.971, 0.5, None),
        (27.843, 2.0, 1.52542),
        (29.081, 3.18, None),
        (55.992, 2.02, 1.62004),  # 5
        (14.459, 7.37, 1.56384),
        (-14.459, 1.0, None),
        (0.0, d8, None),
        (-161.432, 0.24, 1.5254),
        (-497.273, 1.39, 1.60738),  # 10
        (27.997, 0.25, None),
        (25.914, 3.77, 1.54814),
        (-53.395, 4.64, None),
        (-10.842, 1.53, 1.6968),
        (-46.155, d15, None),  # 15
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
