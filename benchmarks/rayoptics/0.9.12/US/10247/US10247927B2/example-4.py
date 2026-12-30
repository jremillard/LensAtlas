"""Projection zoom lens with an image inside, 22 elements, 5.03 to 5.53 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d27, d29, d38, d42
    1: (8.52, 34.5, 11.42, 5.550243),
    2: (0.5, 39.72, 14.23, 5.547664),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17
    1: (-2.2640162, 0.00053061722, 2.0369002e-05, -1.6527451e-06, 2.8887773e-08, 6.2350969e-10, -3.0247136e-11, 1.1421362e-13, 1.3578161e-14, -2.2447677e-16, -1.8977048e-18, 7.5253715e-20, -2.5787284e-22, -8.1128352e-24, 6.6878032e-26, 0.0),
    2: (-8.3365099, 0.00090621521, -0.00016562035, 3.4650488e-05, -4.9207893e-06, 4.8565327e-07, -3.4092899e-08, 1.7345319e-09, -6.4706067e-11, 1.7714618e-12, -3.5176297e-14, 4.9272727e-16, -4.6134183e-18, 2.590146e-20, -6.5925358e-23, 0.0),
    9: (0.0, -2.5081805e-20, -4.7075284e-05, 1.6708557e-06, 1.9774716e-07, -1.8219486e-08, -1.8790834e-10, 6.406001e-11, -1.022182e-12, -7.4466722e-14, 2.0827787e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -3.5119979e-20, -3.392576e-05, 2.1679638e-06, 5.460957e-08, -1.2724556e-08, 2.5233532e-10, 2.7689601e-11, -9.7768428e-13, -1.9182451e-14, 8.4663049e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, 2.0844424e-20, 3.7282001e-05, -9.4089621e-07, -3.4011984e-07, 1.741904e-08, 1.3836119e-09, -1.1582117e-10, -3.0636255e-12, 3.921731e-13, 2.1020871e-15, -7.4580103e-16, 3.4949792e-18, 7.655336e-19, -4.4324163e-21, -3.2892041e-22),
    22: (0.0, 1.6633745e-19, 7.8128438e-05, -3.4489473e-06, -1.9113379e-07, 2.0913085e-08, 1.3729827e-10, -6.1124683e-11, 2.2273722e-13, 1.0821201e-13, -6.5341676e-16, -1.122557e-16, 7.3424286e-19, 6.1741222e-20, -3.1426029e-22, -1.3768474e-23),
}  # fmt: skip


def rows(d27, d29, d38, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-26.5543, 3.5991, 1.491),  # 1
        (-143.5304, 2.9464, None),
        (70.6817, 2.8992, 1.7645),
        (34.9297, 11.0329, None),
        (96.3367, 2.1, 1.834),  # 5
        (24.2679, 12.2389, None),
        (-365.6907, 1.6002, 1.762),
        (32.5829, 10.4612, None),
        (92.9954, 5.1262, 1.491),
        (69.794, 8.4631, None),  # 10
        (678.7665, 9.884, 1.74077),
        (-111.0459, 1.001, None),
        (577.1719, 6.9729, 1.72047),
        (-54.8306, 52.9716, None),
        (50.1031, 8.6795, 1.53775),  # 15
        (-59.4614, 1.9797, None),
        (69.1288, 12.5312, 1.55352),
        (-29.2409, 2.18, 1.80518),
        (24.7051, 9.9491, 1.497),
        (-86.0849, 12.5078, None),  # 20
        (-63.8942, 6.0, 1.491),
        (-47.8402, 1.3763, None),
        (61.6868, 8.18, 1.84666),
        (-145.0029, 81.1441, None),
        (-137.1892, 2.9994, 1.80518),  # 25
        (97.1982, 16.0485, 1.58144),
        (-51.3549, d27, None),
        (89.3315, 8.5106, 1.79952),
        (-199.0812, d29, None),
        (25.2642, 4.9641, 1.83481),  # 30
        (147.6741, 1.2889, None),
        (212.6799, 1.3347, 1.74),
        (17.7524, 10.6876, None),
        (-21.6647, 2.6895, 1.84666),
        (87.4146, 7.6182, 1.53775),  # 35
        (-31.9993, 2.3044, None),
        (301.1198, 6.2403, 1.53775),
        (-32.9713, d38, None),
        (68.9352, 5.6336, 1.89286),
        (-235.4227, 16.0, None),  # 40
        (0.0, 25.0, 1.51633),
        (0.0, d42, None),  # 42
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
