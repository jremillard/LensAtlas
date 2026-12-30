"""Zoom lens, 7 elements, 6.42 to 18.487 mm, f/2.13 to 3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13, d17
    1: (14.7759, 1.77131, 2.34515, 3.98433, 0.49902),
    2: (6.40215, 3.83488, 3.70635, 4.1206, 0.50111),
    3: (1.62729, 7.44342, 5.1094, 4.02033, 0.50375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-10.2252, 0.0, 3.2236e-06, -5.3588e-08, 0.0),
    3: (3.8529, 0.00018071, 3.8543e-06, -6.1982e-08, 0.0),
    5: (-2.4081, -0.00042584, -2.8865e-05, -1.037e-06, 0.0),
    6: (-5.4692, -0.00040486, -1.6488e-05, -6.8729e-07, 0.0),
    7: (0.3254, 0.00018098, 1.9304e-05, 5.1165e-07, 4.3288e-08),
    10: (0.0, -0.00036619, -1.758e-05, -1.2817e-07, 0.0),
    12: (0.0, -0.00025932, 4.3267e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-14.6626, 0.8, 1.58313),  # 1
        (13.6376, 0.3515, 1.70999),
        (23.8797, d3, None),
        (0.0, 0.3, None),
        (8.4853, 1.733, 1.83481),  # 5
        (-18.333, 0.0791, None),
        (8.2088, 1.5797, 1.83481),
        (-63.5592, 0.4, 1.8081),
        (4.3771, d9, None),
        (-53.5288, 0.5, 1.85628),  # 10
        (15.5, d11, None),
        (108.2217, 1.38, 1.9),
        (-9.6, d13, None),
        (0.0, 0.5, 1.5477),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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
