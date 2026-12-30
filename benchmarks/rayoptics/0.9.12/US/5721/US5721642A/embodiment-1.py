"""Zoom lens, 14 elements, 19.682 to 34 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.98  # no value depends on it

POSITIONS = {  # d8, d11, d13, d17, d26
    1: (19.5351, 3.53475, 1.54528, 9.73143, 39.49158),
    2: (12.68258, 7.61249, 4.0589, 7.26988, 42.21435),
    3: (7.1514, 9.6631, 7.08276, 4.61998, 45.32104),
    4: (1.0, 9.97063, 9.83202, 2.0, 51.03575),
    5: (22.07078, 0.99907, 1.54528, 9.73143, 39.49158),
    6: (15.2624, 5.03267, 4.0589, 7.26988, 42.21435),
    7: (9.79958, 7.01491, 7.08276, 4.61998, 45.32105),
    8: (3.76429, 7.20634, 9.83202, 2.0, 51.03575),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.9551e-06, 7.4971e-09, -1.2898e-11, 2.0419e-14),
}  # fmt: skip


def rows(d8, d11, d13, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (42.8646, 2.5, 1.77279),  # 1
        (19.0563, 12.2538, None),
        (-89.7386, 2.0, 1.78797),
        (43.6226, 3.0774, None),
        (-1278.677, 2.7808, 1.75692),  # 5
        (-114.4184, 0.2, None),
        (37.2342, 3.5, 1.75692),
        (70.643, d8, None),
        (58.7658, 1.2, 1.71736),
        (27.8095, 7.7426, 1.5186),  # 10
        (-62.9952, d11, None),
        (40.9312, 2.9396, 1.713),
        (178.2683, d13, None),
        (0.0, 2.0, None),
        (-40.2685, 1.2, 1.7481),  # 15
        (28.7416, 3.3073, 1.80518),
        (203.9851, d17, None),
        (59.1968, 3.8, 1.65844),
        (-63.0449, 1.5, None),
        (79.5746, 2.0, 1.7847),  # 20
        (30.6815, 1.8153, None),
        (121.6247, 3.3377, 1.79668),
        (-76.5204, 0.2, None),
        (275.3981, 6.1577, 1.6228),
        (-21.9059, 1.7, 1.86074),  # 25
        (-60.5026, d26, None),  # 26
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
print(json.dumps(out))
