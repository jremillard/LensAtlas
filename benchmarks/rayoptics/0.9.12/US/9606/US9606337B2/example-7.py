"""Zoom lens, 30 elements, 9.23 to 710.64 mm, f/1.76 to 3.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.46  # no value depends on it

POSITIONS = {  # d10, d20, d22, d30
    1: (3.4238, 284.5381, 1.2485, 2.6912),
    2: (181.0344, 25.8471, 5.8275, 79.1928),
    3: (185.5983, 3.9765, 1.4969, 100.83),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    11: (0.0, -1.8734223e-21, 4.0377651e-07, 2.8838804e-08, -2.3778998e-09, -1.3752036e-10, 3.3235604e-11, -1.1806499e-12, -1.1119723e-13, 8.8174734e-15, 9.1414991e-17, -2.4438511e-17, 2.8333842e-19, 3.4151692e-20, -7.6652516e-22, -2.3926906e-23, 7.0330122e-25, 6.6810099e-27, -2.3184109e-28),
    22: (0.0, -9.4994419e-23, 2.5885178e-08, 8.1208148e-09, -4.4404402e-10, -1.1642324e-11, 2.2808889e-12, -3.8082037e-14, -4.309459e-15, 1.5931457e-16, 3.2617744e-18, -2.2129774e-19, -9.8414232e-23, 1.4709791e-22, -1.2247393e-24, -4.6409036e-26, 6.1748066e-28, 5.3374486e-30, -8.8908536e-32),
    26: (0.0, -1.9744504e-22, -3.727681e-07, -7.141696e-09, 6.132391e-10, -4.5003167e-12, -1.8306327e-12, 7.2409382e-14, 1.787781e-15, -1.497049e-16, 4.0269046e-19, 1.3563698e-19, -1.9299794e-21, -5.715678e-23, 1.3194211e-24, 8.4439905e-27, -3.3787964e-28, 3.6923088e-31, 2.2335912e-32),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 59: radius (0 is flat), thickness, index."""
    return [
        (3055.3747, 4.4, 1.834),  # 1
        (372.1635, 1.9397, None),
        (366.5958, 22.9318, 1.43387),
        (-745.5153, 30.9741, None),
        (447.291, 17.8731, 1.43387),  # 5
        (-1022.1176, 0.1202, None),
        (250.7002, 20.0594, 1.43387),
        (2497.1844, 2.0893, None),
        (173.556, 13.5554, 1.43875),
        (296.5606, d10, None),  # 10
        (-536.2036, 2.8, 1.90366),
        (59.0403, 11.2534, None),
        (-94.9158, 1.7, 2.001),
        (266.5653, 4.8654, None),
        (-73.3496, 1.7, 1.95375),  # 15
        (114.5658, 6.3833, 1.89286),
        (-87.7169, 0.1202, None),
        (660.4559, 10.0644, 1.80518),
        (-42.59, 1.7, 1.816),
        (2697.8154, d20, None),  # 20
        (163.2078, 9.678, 1.53775),
        (-262.889, d22, None),
        (161.2674, 13.715, 1.437),
        (-135.7995, 2.0, 1.5927),
        (-425.7431, 0.25, None),  # 25
        (165.9002, 10.7003, 1.437),
        (-172.4386, 0.1734, None),
        (209.1264, 2.0, 1.8),
        (88.7369, 11.9532, 1.437),
        (-285.7611, d30, None),  # 30
        (0.0, 4.8788, None),
        (-183.6883, 1.5, 1.72916),
        (65.0566, 0.12, None),
        (46.1588, 3.1785, 1.89286),
        (74.911, 3.4315, None),  # 35
        (-155.5064, 1.5, 1.48749),
        (286.4381, 10.8498, None),
        (-46.9919, 1.8, 1.95375),
        (54.2501, 7.9488, 1.84666),
        (-45.8449, 0.2577, None),  # 40
        (-49.2346, 1.8305, 1.801),
        (45.4781, 8.0001, 1.804),
        (-89.8875, 0.1849, None),
        (377.4389, 4.9915, 1.57135),
        (-154.4243, 14.2327, None),  # 45
        (186.3239, 4.9508, 1.58267),
        (-95.3723, 5.4549, None),
        (144.8648, 1.8002, 1.95375),
        (45.1508, 0.3951, None),
        (44.2996, 8.0066, 1.51633),  # 50
        (-70.4722, 0.1425, None),
        (65.054, 6.2761, 1.48749),
        (-59.8318, 1.8002, 1.95375),
        (-463.5944, 0.25, None),
        (0.0, 1.0, 1.51633),  # 55
        (0.0, 0.0, None),
        (0.0, 33.0, 1.60863),
        (0.0, 13.2, 1.51633),
        (0.0, 17.3431, None),  # 59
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
