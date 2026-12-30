"""Zoom lens, 8 elements, 5.09 to 14.81 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d8, d14, d16, d18
    1: (0.6, 19.79, 5.17, 1.41, 1.992284),
    2: (2.17, 14.28, 6.71, 1.61, 1.98718),
    3: (4.37, 9.66, 7.81, 2.19, 1.994051),
    4: (7.42, 5.59, 8.62, 3.16, 1.995552),
    5: (11.11, 2.4, 9.27, 4.24, 1.999879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-2.6409, 0.0007435, -7.7892e-06, -1.4715e-07, -2.8355e-10),
    15: (4.2144, -0.00018509, -3.6863e-06, 2.8349e-08, 1.8786e-09),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (39.435, 2.81, 1.51633),  # 1
        (-107.755, d2, None),
        (31.111, 0.8, 1.83481),
        (11.077, 1.97, None),
        (182.858, 0.6, 1.7725),  # 5
        (8.472, 2.15, None),
        (11.082, 1.76, 1.84666),
        (23.848, d8, None),
        (0.0, 1.6, None),
        (6.771, 1.57, 1.8061),  # 10
        (-136.85, 0.2, None),
        (7.031, 1.39, 1.6968),
        (68.747, 0.5, 1.84666),
        (3.997, d14, None),
        (15.333, 1.52, 1.7433),  # 15
        (-41.507, d16, None),
        (0.0, 3.12, 1.51633),
        (0.0, d18, None),  # 18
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
