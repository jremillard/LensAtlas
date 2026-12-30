"""Zoom projection lens, 11 elements, 16.75 to 26.71 mm, f/2.21 to 2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d9, d13, d21, d23
    1: (23.94, 0.5, 33.5, -0.4596534),
    2: (13.51, 1.9, 38.18, -0.5535288),
    3: (5.28, 3.83, 43.83, -0.6896958),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    14: (-102.9216983, 0.0015163079, -0.0011456092, 0.00040857646, -5.6920813e-05, 9.7678014e-07, 4.5800943e-07, -1.5635108e-08, -3.68217e-09, 2.339946e-10),
    15: (-2416.728325, 0.0014028474, -0.0010306284, 0.00040780492, -5.5341152e-05, 5.0725079e-07, 4.1678188e-07, 7.126393e-09, -6.1489396e-09, 3.2173875e-10),
}  # fmt: skip


def rows(d9, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (74.725, 5.26, 1.51633),  # 1
        (1007.188, 0.5, None),
        (43.572, 0.9, 1.6516),
        (20.715, 5.56, None),
        (114.142, 0.9, 1.79952),  # 5
        (23.479, 3.65, None),
        (129.456, 4.63, 1.80518),
        (-68.141, 1.5, 1.56384),
        (38.158, d9, None),
        (61.988, 2.9, 1.83481),  # 10
        (-122.337, 22.55, None),
        (30.027, 4.24, 1.56384),
        (-34.762, d13, None),
        (-37.368, 1.0, 1.68893),
        (-107.085, 2.51, None),  # 15
        (-17.164, 0.9, 1.84666),
        (43.946, 0.2, None),
        (52.098, 4.14, 1.60311),
        (-27.831, 0.2, None),
        (-147.678, 4.0, 1.80518),  # 20
        (-21.436, d21, None),
        (0.0, 3.0, None),
        (0.0, d23, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
