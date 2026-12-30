"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.09 to 4.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.73, 10.76, 2.74, 2.81),
    2: (3.65, 3.56, 9.08, 3.04),
    3: (13.26, 0.77, 10.01, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000181913, -7.45514e-06, 1.16696e-07, -6.24258e-10),
    6: (0.0, 3.02384e-05, 2.1107e-05, -1.27196e-06, 4.98377e-09),
    9: (-0.063, 0.000266985, 5.08873e-06, -1.46937e-07, 0.0),
    12: (0.0, -0.000920807, -4.91248e-06, -3.02284e-06, 3.84485e-07),
    13: (0.0, 0.000502906, 7.33058e-06, -5.38763e-06, 6.41876e-07),
    17: (0.0, 2.80646e-06, 1.03678e-05, -3.21345e-07, 4.86255e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (19.964, 0.8, 1.92286),  # 1
        (15.354, 0.22, None),
        (16.981, 3.1, 1.76802),
        (321.532, d4, None),
        (-79.4, 0.82, 1.883),  # 5
        (6.026, 2.65, None),
        (-512.296, 2.0, 2.0017),
        (-14.19, 0.13, None),
        (-10.837, 0.67, 1.816),
        (-38.82, d10, None),  # 10
        (0.0, 0.1, None),
        (5.567, 2.7, 1.58913),
        (-10.835, 0.1, None),
        (5.426, 1.39, 1.59201),
        (13.374, 0.8, 2.00069),  # 15
        (3.434, d16, None),
        (21.181, 2.07, 1.7433),
        (-23.592, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.36, None),  # 22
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
