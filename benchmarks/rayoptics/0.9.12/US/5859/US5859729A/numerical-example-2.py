"""Zoom lens, 8 elements, 28.9 to 77.19 mm, f/4.57 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (2.23, 16.41, 5.09, 39.43904),
    2: (10.82, 7.74, 3.96, 49.24349),
    3: (20.92, 1.5, 3.15, 56.29744),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 6.365e-05, 1.177e-07, 5.752e-09, -2.328e-11),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (36.17, 1.5, 1.84665),  # 1
        (26.55, 0.18, None),
        (27.01, 6.7, 1.71299),
        (134.87, d4, None),
        (108.06, 1.1, 1.71299),  # 5
        (11.22, 4.73, None),
        (-133.04, 1.0, 1.71299),
        (25.37, 0.12, None),
        (16.87, 3.0, 1.76182),
        (78.12, d10, None),  # 10
        (0.0, 0.5, None),
        (18.89, 3.15, 1.71999),
        (-18.17, 0.15, None),
        (-17.41, 1.0, 1.78472),
        (-949.72, 4.88, None),  # 15
        (0.0, d16, None),
        (-49.86, 1.5, 1.49171),
        (-27.09, d18, None),  # 18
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
