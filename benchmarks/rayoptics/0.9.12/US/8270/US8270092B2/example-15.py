"""Projection zoom lens, 13 elements, 1 to 1.66 mm, f/1.7 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d12, d22, d26
    1: (1.273, 1.503, 0.215, 0.034, 3.26735e-05),
    2: (0.652, 0.938, 0.864, 0.564, 0.0003908762),
    3: (0.442, 0.467, 1.205, 0.902, -0.0004556463),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-2.6995, 0.19307, 0.26069, -0.7074, 0.56248, -0.14807, -0.046762, 0.030053, 0.011119, -0.006308, -0.005545, 0.003018),
    2: (0.0, 0.24691, -0.093139, 0.16215, -0.4057, 0.19941, 0.11713, -0.052635, -0.03445, -0.01631, 0.02551, -0.004207),
}  # fmt: skip


def rows(d4, d10, d12, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-4.296, 0.229, 1.491),  # 1
        (0.0, 0.681, None),
        (-3.958, 0.087, 1.6779),
        (1.895, d4, None),
        (-11.236, 0.08, 1.4875),  # 5
        (3.657, 0.093, None),
        (4.985, 0.27, 1.834),
        (-5.318, 0.017, None),
        (2.431, 0.222, 1.7859),
        (13.643, d10, None),  # 10
        (2.237, 0.204, 1.4875),
        (-25.261, d12, None),
        (-4.249, 0.057, 1.8467),
        (1.032, 0.203, 1.6968),
        (2.708, 0.063, None),  # 15
        (51.1, 0.172, 1.834),
        (-2.121, 0.099, None),
        (-1.075, 0.068, 1.74),
        (3.695, 0.394, 1.4875),
        (-1.518, 0.018, None),  # 20
        (8.611, 0.318, 1.8052),
        (-2.543, d22, None),
        (6.839, 0.253, 1.7725),
        (-4.777, 0.701, None),
        (0.0, 1.506, 1.5163),  # 25
        (0.0, d26, None),  # 26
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
