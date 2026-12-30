"""Zoom lens, 11 elements, 12 to 23.19 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.57  # no value depends on it

POSITIONS = {  # object distance, d9, d11, d20
    1: (1e10, 20.58763, 3.95531, 22.24374),
    2: (1e10, 9.85571, 3.95531, 28.58584),
    3: (1e10, 1.74991, 3.95531, 37.8417),
    4: (165.30458, 22.39294, 2.15, 22.24374),
    5: (168.3542, 11.66102, 2.15, 28.58584),
    6: (180.0, 3.55522, 2.15, 37.8417),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 1.17858e-05, -4.46786e-09, -1.01693e-10, -3.49263e-14),
    19: (1.0, -5.89604e-05, -1.29665e-07, -2.95353e-09, 0.0),
}  # fmt: skip


def rows(d9, d11, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (31.1, 2.5, 1.8047),  # 1
        (15.025, 6.6, None),
        (40.84, 1.5, 1.90366),
        (13.0, 5.17, None),
        (-141.4, 4.9, 1.56732),  # 5
        (-15.38, 1.2, 1.7725),
        (90.0, 0.81, None),
        (37.716, 4.28, 1.72825),
        (-48.47, d9, None),
        (52.71, 2.17, 1.7433),  # 10
        (-247.8, d11, None),
        (0.0, 1.92, None),
        (14.27, 5.0, 1.51823),
        (-27.05, 0.92, 1.7725),
        (71.38, 3.52, None),  # 15
        (22.3, 1.0, 1.90366),
        (10.57, 6.2, 1.497),
        (-15.814, 0.67, None),
        (-23.28, 1.57, 1.8047),
        (-125.2, d20, None),  # 20
        (0.0, 2.79, 1.5168),
        (0.0, 1.0, None),  # 22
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
