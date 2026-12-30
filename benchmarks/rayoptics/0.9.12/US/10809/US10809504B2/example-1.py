"""Zoom lens, 22 elements, 7.72 to 344.326 mm, f/1.85 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.39  # no value depends on it

POSITIONS = {  # d10, d17, d20, d24, d30, d36, d41
    1: (0.5, 0.519, 52.73, 15.442, 13.182, 0.5, 4.53392),
    2: (33.604, 1.17, 3.743, 22.219, 18.639, 3.498, 4.53395),
    3: (55.536, 0.426, 0.501, 0.501, 0.501, 25.408, 4.53529),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, 1.6833155e-07, -1.6218537e-08, 4.6233744e-10, 9.0900562e-11, -4.0965836e-12, -1.5250446e-13, 7.6966406e-15, 1.1846398e-16, -6.5023341e-18, -4.3206306e-20, 2.6037275e-21, 5.9708852e-24, -4.0260539e-25),
    3: (0.0, 0.0, -3.3018178e-07, 2.3931508e-08, 4.7186271e-10, -3.1903571e-10, 1.7620807e-11, 3.8790096e-14, -2.3063396e-14, 3.3221041e-16, 9.8776326e-18, -2.4380837e-19, -6.0428212e-22, 4.860593e-23, -2.9494273e-25),
    11: (0.0, -1.6797038e-20, -2.172289e-06, 1.469938e-06, -3.2491375e-07, 2.127637e-08, 1.2103806e-09, -1.6261009e-10, -2.1944341e-12, 5.080179e-13, 3.615675e-15, -7.4856001e-16, -5.8468179e-18, 4.2254609e-19, 3.5046952e-21),
    25: (0.0, 0.0, -1.0454424e-06, 0.0, 3.0027203e-10, 0.0, 3.1065947e-12, 0.0, 3.8956449e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    26: (0.0, 0.0, 2.6720046e-06, 0.0, 2.1232271e-10, 0.0, 1.6356561e-12, 0.0, 7.6578184e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d20, d24, d30, d36, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-145.50144, 1.169, 1.720467),  # 1
        (140.3132, 0.353, None),
        (144.62516, 12.5, 1.433871),
        (-115.94923, 7.763, None),
        (149.12137, 8.176, 1.433871),  # 5
        (-224.18863, 0.101, None),
        (96.2741, 7.98, 1.433871),
        (-829.95478, 0.201, None),
        (61.83753, 4.789, 1.725666),
        (120.09878, d10, None),  # 10
        (80.37514, 0.7, 2.001003),
        (15.35893, 4.27, None),
        (-123.88625, 0.701, 1.896544),
        (50.42943, 0.751, None),
        (164.49409, 5.78, 1.892785),  # 15
        (-13.00018, 0.711, 1.882991),
        (117.98457, d17, None),
        (28.42392, 3.242, 1.527229),
        (-76.07112, 0.701, 1.88299),
        (173.56352, d20, None),  # 20
        (0.0, 2.501, None),
        (-31.46722, 0.711, 1.89464),
        (48.3869, 2.477, 1.91439),
        (-224.76152, d24, None),
        (55.65989, 6.723, 1.689373),  # 25
        (-67.21927, 0.1, None),
        (39.55911, 7.922, 1.561724),
        (-89.84405, 0.7, 1.88299),
        (33.90213, 5.76, 1.56143),
        (536.21617, d30, None),  # 30
        (38.14812, 7.239, 1.500418),
        (-62.99151, 0.101, None),
        (67.41065, 0.701, 1.882993),
        (19.07187, 11.274, 1.56484),
        (-21.20635, 0.701, 1.877064),  # 35
        (-157.00744, d36, None),
        (106.95787, 2.391, 1.437001),
        (-121.56127, 5.8, None),
        (0.0, 33.0, 1.608589),
        (0.0, 13.2, 1.516329),  # 40
        (0.0, d41, None),  # 41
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
