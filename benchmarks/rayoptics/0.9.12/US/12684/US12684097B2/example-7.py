"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.2  # no value depends on it

POSITIONS = {  # d24, d26, d31, d33, d39, d45
    1: (9.28, 18.8, 1.6, 8.41, 1.72, 0.1972),
    2: (0.51, 20.48, 5.3, 2.33, 11.18, 0.1972),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21
    1: (-1.62182769, 0.0038383286, -9.1338843e-05, -9.2642946e-06, 6.1979184e-07, -1.2013722e-09, -1.0289975e-09, 2.4603555e-11, 7.5394098e-13, -3.5418247e-14, -1.3875271e-16, 2.4269892e-17, -1.4448904e-19, -9.0477567e-21, 1.0287934e-22, 1.7734342e-24, -2.6566534e-26, -1.4403762e-28, 2.5420114e-30, 0.0),
    2: (-2.5355807, 0.0041488459, -0.00023934025, 1.7407229e-05, -1.3112112e-06, 5.7395918e-08, -1.2369484e-09, -8.2624924e-12, 1.7199913e-12, -5.4804872e-14, 2.4498811e-16, 2.5351261e-17, -4.1895134e-19, -1.172968e-20, 6.3495989e-22, -1.3900584e-23, 1.7876263e-25, -1.3330589e-27, 4.5847762e-30, 0.0),
    19: (-2.5858446, 0.0, -3.1436112e-06, 1.8988477e-06, 7.1757499e-07, -3.9723233e-08, -1.1179392e-09, -1.4712815e-09, 1.566213e-10, 1.1495137e-11, -1.8199602e-12, -1.2111742e-14, 8.494724e-15, -1.3113249e-16, -1.9838931e-17, 5.2772279e-19, 2.3110316e-20, -7.7451336e-22, -1.0716205e-23, 4.1120282e-25),
    20: (0.5000003, 0.0, 7.6973804e-06, 8.5277807e-06, -9.7103093e-07, 1.4549716e-07, -1.4673944e-09, -3.0192864e-09, 2.420371e-10, 1.5271251e-11, -2.2399054e-12, -1.0041288e-14, 9.1007465e-15, -1.472354e-16, -1.919129e-17, 5.1715263e-19, 2.0568448e-20, -6.94025e-22, -8.8791568e-24, 3.4253753e-25),
    23: (0.1231593, 0.0, 2.7980397e-05, 3.3011358e-07, -5.5218352e-08, -1.9661014e-09, 1.1311924e-10, 9.1972123e-12, 1.2024901e-13, -2.736778e-14, -9.6453886e-16, 3.7099297e-17, 1.4138423e-18, -1.8144292e-20, -6.3616164e-22, 0.0, 0.0, 0.0, 0.0, 0.0),
    24: (0.010787, 0.0, 2.1082832e-05, 1.0088926e-07, -2.5617355e-09, -2.0688133e-09, -1.7786537e-10, 2.1945902e-11, 4.8976352e-13, -6.7870971e-14, -4.6364679e-16, 8.4657946e-17, 8.2628331e-20, -3.7566623e-20, 7.3930362e-23, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d24, d26, d31, d33, d39, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-12.6157, 4.0009, 1.53158),  # 1
        (-24.7934, 8.0, None),
        (52.0365, 1.7183, 1.8919),
        (17.9588, 6.7548, None),
        (56.661, 1.0, 1.83481),  # 5
        (14.1039, 11.0609, None),
        (-23.8425, 6.5, 1.58913),
        (-35.128, 5.2229, None),
        (-22.9585, 4.1681, 1.48749),
        (-38.414, 2.304, None),  # 10
        (641.903, 4.2611, 1.48749),
        (-28.3969, 19.7628, None),
        (60.6983, 1.9616, 1.84666),
        (0.0, 41.7263, None),
        (36.7331, 9.9395, 1.58913),  # 15
        (-31.0542, 1.1, 1.84666),
        (25.7764, 12.7242, 1.497),
        (-33.3333, 0.2, None),
        (-55.8462, 3.2703, 1.51007),
        (-31.8968, 20.0469, None),  # 20
        (29.8254, 5.1315, 1.5168),
        (48.3278, 68.5344, None),
        (-29.8212, 4.1806, 1.51007),
        (-32.341, d24, None),
        (91.4448, 5.5785, 1.804),  # 25
        (-94.8015, d26, None),
        (58.839, 1.0, 1.84666),
        (18.707, 5.8312, 1.60562),
        (-571.9766, 5.5086, None),
        (2073.8039, 3.0516, 1.54814),  # 30
        (-34.2355, d31, None),
        (-43.6933, 1.0666, 1.80518),
        (-130.3348, d33, None),
        (0.0, 13.6056, None),
        (-15.7462, 0.95, 1.7725),  # 35
        (31.3828, 5.1345, 1.497),
        (-26.6009, 0.201, None),
        (147.6832, 8.1395, 1.497),
        (-19.5755, d39, None),
        (118.2224, 1.923, 1.84666),  # 40
        (319.0508, 0.1008, None),
        (90.301, 3.2453, 1.84666),
        (-176.8956, 12.0, None),
        (0.0, 26.05, 1.51633),
        (0.0, d45, None),  # 45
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
