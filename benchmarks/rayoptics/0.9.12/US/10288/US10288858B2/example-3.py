"""Projection zoom lens with an image inside, 24 elements, 5.68 to 6.23 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.28  # no value depends on it

POSITIONS = {  # d12, d16, d22, d24, d45
    1: (3.51, 51.4, 10.41, 1.56, 1.646044),
    2: (0.63, 48.23, 14.07, 3.96, 1.62429),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17
    1: (-2.294816, 0.00038495583, 1.7093955e-05, -1.1419364e-06, 1.764696e-08, 3.6676536e-10, -1.6315028e-11, 6.5869236e-14, 6.2753375e-15, -1.0417214e-16, -6.8315011e-19, 3.0068761e-20, -1.1860419e-22, -2.8017814e-24, 2.3349391e-26, 0.0),
    2: (-221877.09, 0.0008342233, -0.00016972515, 3.380906e-05, -4.7388093e-06, 4.6523031e-07, -3.2487696e-08, 1.6432282e-09, -6.0923114e-11, 1.6576225e-12, -3.2718403e-14, 4.5561276e-16, -4.2406242e-18, 2.3658302e-20, -5.9792079e-23, 0.0),
    9: (0.0, 0.0, -5.3337724e-05, -2.1633597e-07, 4.204106e-07, -1.9976629e-08, -1.1634782e-09, 1.1691898e-10, -6.2289505e-13, -1.7773914e-13, 4.3864774e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -5.4366593e-05, 2.8117472e-06, 9.3637861e-08, -1.8225813e-08, 3.4854173e-10, 4.5037726e-11, -1.6734619e-12, -3.967881e-14, 1.886923e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 2.8413466e-20, 6.46863e-06, -5.4702603e-07, 1.3660452e-08, -3.9280151e-09, 2.1620998e-10, 9.7121149e-12, -1.4127123e-12, 2.9197135e-14, 2.5948482e-15, -1.2403146e-16, -1.7305295e-18, 1.4738956e-19, 3.0568342e-22, -5.8630219e-23),
    24: (0.0, 0.0, 1.4247929e-05, -1.1097802e-06, 6.4593671e-08, -2.5927254e-09, -1.7695249e-10, 1.7291644e-11, 6.0787056e-14, -3.3286021e-14, 1.5820836e-16, 3.2637351e-17, -1.4542159e-19, -1.6509745e-20, 3.4204453e-23, 3.3936482e-24),
}  # fmt: skip


def rows(d12, d16, d22, d24, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-33.3549, 4.5423, 1.491),  # 1
        (-5065.37, 5.9902, None),
        (80.9847, 2.901, 1.67289),
        (31.1782, 11.0876, None),
        (97.8819, 2.0995, 1.87193),  # 5
        (21.6735, 12.0505, None),
        (-289.0575, 1.6009, 1.53775),
        (134.9108, 3.0401, None),
        (37.9607, 5.9955, 1.497),
        (35.1417, 3.7688, None),  # 10
        (-332.3341, 6.4602, 1.84666),
        (-296.9769, d12, None),
        (160.5621, 5.0435, 1.66658),
        (-78.2672, 0.4009, None),
        (137.7917, 3.0005, 1.53775),  # 15
        (-247.4245, d16, None),
        (88.9585, 9.5795, 1.66912),
        (-63.1975, 0.271, None),
        (84.9746, 14.8103, 1.6417),
        (-33.79, 1.3076, 1.76182),  # 20
        (35.1789, 12.7344, 1.497),
        (2804.1075, d22, None),
        (-49.2178, 4.1449, 1.84666),
        (-46.9466, d24, None),
        (185.4147, 16.4474, 2.00178),  # 25
        (-39.2914, 5.3619, 1.99984),
        (-167.0131, 24.9991, None),
        (80.6589, 2.1255, 1.86759),
        (29.1257, 16.5628, 1.80518),
        (100.594, 58.9828, None),  # 30
        (187.0421, 8.0396, 1.84666),
        (-116.9031, 67.9077, None),
        (30.2047, 4.1094, 1.84037),
        (396.8352, 1.3786, None),
        (-1600.5607, 1.201, 1.5997),  # 35
        (20.8952, 9.2315, None),
        (-23.0272, 1.201, 1.80518),
        (114.238, 6.273, 1.53775),
        (-28.2632, 0.2002, None),
        (95.2262, 7.7187, 1.497),  # 40
        (-35.5043, 27.9785, None),
        (56.1707, 14.7266, 1.89286),
        (1347.2328, 13.1, None),
        (0.0, 32.3, 1.51633),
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
