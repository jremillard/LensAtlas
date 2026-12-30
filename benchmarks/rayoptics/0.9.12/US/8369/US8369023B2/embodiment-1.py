"""Zoom lens, 10 elements, 4.380 to 41.172 mm, f/3.240 to 5.897. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19
    1: (0.575, 13.831, 4.313, 3.104),
    2: (8.572, 5.768, 10.455, 3.0),
    3: (18.756, 1.1, 14.633, 2.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-38.08605, -0.001933574, 0.0001102705, -2.367617e-06, 1.321229e-08),
    9: (-6.11824, -0.000893066, 0.000100616, -2.016335e-06, 0.0),
    13: (-0.92295, 0.0002541269, -1.302114e-05, 1.165031e-05, -1.736424e-07),
    14: (-9.34473, 0.0005361785, -1.219555e-05, 1.15517e-05, 0.0),
    18: (0.49483, 0.0002748435, 0.0, 0.0, 0.0),
    19: (-0.99753, 0.0005341231, -1.101354e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (23.404, 0.93, 1.931644),  # 1
        (17.14, 2.71, 1.497436),
        (56.074, 0.1, None),
        (26.611, 1.88, 1.822682),
        (91.0, d5, None),  # 5
        (86.195, 0.6, 1.872825),
        (5.994, 2.66, None),
        (-80.217, 0.66, 1.798889),
        (8.536, 0.28, None),
        (9.735, 1.19, 1.92286),  # 10
        (99.0, d11, None),
        (0.0, 0.3, None),
        (4.643, 1.53, 1.579828),
        (-14.681, 0.1, None),
        (5.628, 1.14, 1.651599),  # 15
        (8.856, 0.45, 1.856256),
        (3.206, d17, None),
        (35.037, 1.67, 1.496997),
        (-12.728, d19, None),
        (0.0, 0.3, 1.516798),  # 20
        (0.0, 0.3, None),
        (0.0, 0.5, 1.516798),
        (0.0, 0.4, None),  # 23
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
