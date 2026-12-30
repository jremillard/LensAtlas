"""Zoom lens, 31 elements, 16.12 to 175.84 mm, f/3.31 to 3.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.81  # no value depends on it

POSITIONS = {  # d18, d20, d29, d32
    1: (0.7437, 0.7, 53.4188, 28.1125),
    2: (41.1478, 27.2923, 12.272, 2.2629),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    10: (0.0, -3.59585347e-07, -3.44544687e-11, 1.74600701e-12, 1.26687364e-13, -3.93732735e-15, -3.12292081e-17, 1.37321024e-18),
    21: (0.0, 2.06059258e-06, 0.0, -3.43584551e-09, 0.0, 8.22402356e-13, 0.0, -3.6115159e-15),
}  # fmt: skip


def rows(d18, d20, d29, d32):
    """Surfaces 1 to 56: radius (0 is flat), thickness, index."""
    return [
        (623.7136, 2.1875, 1.83481),  # 1
        (89.9324, 13.7, None),
        (-119.328, 0.9475, 1.7725),
        (145.9375, 6.9938, 1.84666),
        (-312.5, 0.05, None),  # 5
        (-310.0, 0.9375, 1.84666),
        (-594.1855, 4.0524, None),
        (140.4196, 10.9875, 1.497),
        (-140.4196, 0.25, None),
        (171.8877, 6.1062, 1.48749),  # 10
        (-399.642, 0.3313, None),
        (-623.1739, 2.0625, 1.72047),
        (76.6812, 8.3563, 1.497),
        (610.1458, 10.4727, None),
        (187.299, 8.15, 1.59282),  # 15
        (-187.299, 0.1875, None),
        (85.8984, 8.75, 1.497),
        (0.0, d18, None),
        (112.6237, 3.3875, 1.437),
        (-569.7959, d20, None),  # 20
        (396.8709, 0.9375, 2.00069),
        (25.4164, 5.3, None),
        (-41.3924, 0.75, 1.59282),
        (49.2937, 2.1688, None),
        (-273.2984, 5.3876, 1.5927),  # 25
        (-19.385, 0.9375, 1.59282),
        (-128.0349, 0.1875, None),
        (60.1205, 3.05, 1.738),
        (-108.9674, d29, None),
        (-32.3907, 0.8188, 1.497),  # 30
        (54.3694, 1.5625, 1.84661),
        (127.6922, d32, None),
        (0.0, 1.2313, None),
        (130.2623, 3.5688, 1.7432),
        (-52.3851, 0.6625, None),  # 35
        (-39.6888, 1.0313, 1.72047),
        (-62.2142, 1.25, None),
        (37.3188, 4.2888, 1.56883),
        (-70.0, 0.5, 1.56883),
        (-264.5894, 0.1875, None),  # 40
        (21.3446, 6.4688, 1.437),
        (-100.4438, 0.8125, 1.90366),
        (34.6261, 2.375, None),
        (-145.2415, 2.325, 1.84661),
        (-32.5, 0.8813, 1.83481),  # 45
        (-64.4628, 4.5875, None),
        (28.0998, 2.675, 1.497),
        (-105.7837, 1.4625, None),
        (131.645, 0.625, 1.883),
        (11.8312, 6.8251, 1.437),  # 50
        (-18.39, 0.5625, 1.7725),
        (-233.1378, 22.9313, None),
        (101.9411, 1.2, 1.80518),
        (0.0, 2.1875, None),
        (0.0, 1.4375, 1.51633),  # 55
        (0.0, 17.625, None),  # 56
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
print(json.dumps(out))
