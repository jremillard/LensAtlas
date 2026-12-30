"""Zoom lens, 9 elements, 28.9 to 77.18 mm, f/4.6 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d20
    1: (2.11, 15.24, 2.5, 39.16019),
    2: (10.57, 7.71, 1.84, 47.36407),
    3: (20.5, 1.5, 1.33, 54.11436),
}

ASPHERES = {  # surface: K, A4, A6
    18: (0.0, 9.156e-05, 4.162e-08),
}  # fmt: skip


def rows(d4, d10, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (33.94, 1.5, 1.84665),  # 1
        (25.51, 0.22, None),
        (26.03, 7.0, 1.69679),
        (127.3, d4, None),
        (89.22, 1.1, 1.71299),  # 5
        (10.93, 4.7, None),
        (-107.83, 1.0, 1.71299),
        (22.92, 0.12, None),
        (16.59, 3.05, 1.76182),
        (93.07, d10, None),  # 10
        (0.0, 1.0, None),
        (15.64, 2.85, 1.66671),
        (-23.93, 0.03, None),
        (-24.07, 1.0, 1.80518),
        (65.66, 5.43, None),  # 15
        (0.0, d16, None),
        (20.57, 3.55, 1.6779),
        (-29.37, 0.12, None),
        (-54.19, 1.2, 1.71999),
        (25.73, d20, None),  # 20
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
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
