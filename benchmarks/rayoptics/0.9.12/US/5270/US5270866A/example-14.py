"""Zoom lens, 10 elements, 36 to 102 mm, f/2.9 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (18.83, 8.92, 15.39753),
    2: (5.24, 5.16, 34.5054),
    3: (0.38, 1.05, 63.95731),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.505e-05, 5.09e-08, -8.986e-10, 2.451e-12),
    16: (0.0, 1.408e-05, 1.007e-08, -1.436e-09, 1.749e-11),
    18: (0.0, -2.344e-05, 2.38e-07, -2.749e-09, 1.088e-11),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-66.84, 2.2, 1.80518),  # 1
        (-42.68, 1.0, None),
        (-49.553, 1.1, 1.883),
        (26.923, 0.15, None),
        (20.655, 3.6, 1.68893),  # 5
        (101.425, d6, None),
        (72.649, 2.8, 1.48749),
        (-31.394, 0.15, None),
        (15.395, 3.6, 1.66672),
        (-1169.65, 1.0, 1.92286),  # 10
        (54.093, 1.8, None),
        (0.0, 1.8, None),
        (-32.304, 1.22, 1.7552),
        (20.991, 1.35, None),
        (58.071, 2.59, 1.68893),  # 15
        (-20.716, d16, None),
        (-33.059, 3.16, 1.68893),
        (-17.339, 2.91, None),
        (-12.746, 1.1, 1.72916),
        (-70.756, d20, None),  # 20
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
