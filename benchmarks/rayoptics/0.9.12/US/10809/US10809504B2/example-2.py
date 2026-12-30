"""Zoom lens, 22 elements, 7.881 to 351.511 mm, f/1.85 to 5.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.39  # no value depends on it

POSITIONS = {  # d10, d17, d20, d24, d30, d36, d38, d41
    1: (0.5, 1.246, 52.364, 16.67, 13.237, 0.501, 5.801, 5.13765),
    2: (33.674, 1.625, 4.007, 22.821, 18.456, 2.874, 6.862, 5.13713),
    3: (55.554, 0.417, 0.501, 0.501, 0.501, 26.88, 5.966, 5.1375),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, 3.6539294e-08, 7.67663e-09, -4.4846802e-10, 2.7580547e-11, -4.338209e-13, -7.4007416e-14, 2.1512956e-15, 6.6974934e-17, -2.286849e-18, -2.5944245e-20, 9.9678581e-22, 3.6427998e-24, -1.5812056e-25),
    3: (0.0, -2.4970998e-20, -1.272173e-07, -1.0991393e-08, 1.4406414e-09, -1.7042207e-10, 8.9334308e-12, -3.6262517e-14, -1.0512798e-14, 2.34132e-16, 3.108737e-18, -1.4321309e-19, 5.040926e-22, 2.5326465e-23, -2.440522e-25),
    11: (0.0, 0.0, 8.8698616e-07, -1.1607106e-06, 3.553232e-07, -3.2996031e-08, -3.3417406e-09, 7.2516545e-10, -8.6382973e-12, -4.4205134e-12, 1.5426093e-13, 1.1441949e-14, -4.9272363e-16, -1.0918585e-17, 4.8993741e-19),
    25: (0.0, 0.0, -1.1859297e-06, 0.0, 9.2385941e-10, 0.0, 9.6138036e-13, 0.0, 4.2083965e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    26: (0.0, 0.0, 2.6367998e-06, 0.0, 7.5189466e-10, 0.0, -8.7232853e-14, 0.0, 6.6546398e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d20, d24, d30, d36, d38, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-145.94682, 1.178, 1.720467),  # 1
        (141.36897, 0.354, None),
        (143.9863, 12.5, 1.433871),
        (-114.37606, 7.897, None),
        (149.23003, 7.933, 1.433871),  # 5
        (-230.22694, 0.101, None),
        (95.145, 7.981, 1.433871),
        (-962.53095, 0.201, None),
        (61.19503, 5.038, 1.697002),
        (119.28764, d10, None),  # 10
        (80.44312, 0.701, 2.001003),
        (15.40166, 4.283, None),
        (-125.30403, 0.701, 1.900433),
        (50.70505, 0.71, None),
        (160.9832, 5.569, 1.89286),  # 15
        (-13.30012, 0.71, 1.882997),
        (118.72167, d17, None),
        (28.55007, 3.118, 1.539956),
        (-75.36503, 0.701, 1.882997),
        (173.50403, d20, None),  # 20
        (0.0, 2.5, None),
        (-32.19095, 0.711, 1.910823),
        (50.92641, 2.327, 1.945945),
        (-217.67334, d24, None),
        (53.9935, 6.799, 1.666718),  # 25
        (-64.23667, 0.1, None),
        (38.55616, 7.982, 1.53775),
        (-85.37278, 0.701, 1.882997),
        (33.00764, 5.758, 1.568832),
        (641.17606, d30, None),  # 30
        (40.6942, 6.789, 1.516798),
        (-63.71247, 0.141, None),
        (68.07991, 0.701, 1.882997),
        (19.21065, 10.657, 1.572501),
        (-21.96187, 0.7, 1.882997),  # 35
        (-144.02761, d36, None),
        (213.94814, 2.025, 1.437001),
        (-116.70484, d38, None),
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
