"""Zoom lens, 11 elements, 6.05519 to 29.95973 mm, f/3.95 to 4.5607. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d13, d16, d19
    1: (0.59892, 9.68983, 6.29785, 3.9918),
    2: (5.4578, 4.83359, 3.8781, 6.40883),
    3: (8.88569, 1.40293, 1.99695, 8.29263),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.121, -8.5962e-05, -3.3992e-07, -4.2756e-09),
    11: (-0.3051, -0.00090483, -2.2287e-05, 0.0),
    12: (0.1584, -0.00066068, 0.00018498, 0.0),
    13: (-0.3298, -0.00077051, 1.5196e-05, 0.0),
    15: (0.0634, -0.00026975, -4.711e-06, 3.7159e-07),
    17: (-0.1076, -0.00024926, 1.4555e-06, -1.1053e-07),
    22: (-0.0608, 6.2948e-05, -3.6443e-06, -2.5577e-08),
}  # fmt: skip


def rows(d6, d13, d16, d19):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (23.4164, 1.0, 2.14352),  # 1
        (12.3685, 2.1, None),
        (0.0, 9.6, 2.14352),
        (0.0, 0.2, None),
        (12.0161, 2.8, 1.7432),  # 5
        (-31.4829, d6, None),
        (-77.7833, 0.5, 1.804),
        (9.2558, 0.6, None),
        (-24.7186, 0.5, 1.788),
        (14.6147, 0.4, None),  # 10
        (-59.5793, 0.5, 1.63494),
        (-5.705, 0.5, 1.7432),
        (113.3954, d13, None),
        (0.0, 0.8, None),
        (10.2399, 1.5, 1.51633),  # 15
        (-21.7225, d16, None),
        (20.7012, 1.8, 1.7432),
        (-10.166, 0.5, 1.8081),
        (-15.5823, d19, None),
        (-27.6698, 0.6, 2.14352),  # 20
        (14.3453, 6.852, None),
        (7.6257, 2.5, 1.5254),
        (-356.4985, 2.5662, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.799, None),  # 25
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 23, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
print(json.dumps(out))
