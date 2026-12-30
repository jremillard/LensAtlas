"""Zoom lens, 8 elements, 6.007 to 17.998 mm, f/2.75 to 4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d10, d11, d16, d18
    1: (0.79769, 13.61214, 7.70485, 1.69969, 3.74084),
    2: (7.29414, 7.11013, 4.37777, 5.42936, 3.33843),
    3: (13.01239, 1.39751, 1.19903, 10.44566, 1.50064),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00021223, -3.9476e-06, -2.3492e-07),
    12: (0.0, -9.9966e-05, -4.877e-06, 7.8835e-07),
    13: (0.0, 0.00016853, 4.2908e-06, 8.3613e-07),
    17: (0.0, -0.00035205, -1.4117e-06, -1.1635e-07),
}  # fmt: skip


def rows(d6, d10, d11, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (31.4475, 1.0, 1.80518),  # 1
        (10.0029, 2.8, None),
        (0.0, 12.0, 1.8061),
        (0.0, 0.3, None),
        (40.9109, 3.1, 1.7725),  # 5
        (-18.5523, d6, None),
        (-27.7365, 0.9, 1.8061),
        (6.1675, 0.6, None),
        (7.8689, 2.5, 1.7552),
        (541.913, d10, None),  # 10
        (0.0, d11, None),
        (6.8303, 2.2, 1.7432),
        (-168.3254, 0.15, None),
        (10.3767, 2.5, 1.60311),
        (-100.0, 0.7, 1.84666),  # 15
        (4.2552, d16, None),
        (6.4363, 2.0, 1.58313),
        (16.8235, d18, None),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),  # 20
        (0.0, 0.75, 1.51633),
        (0.0, 1.3596, None),  # 22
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
