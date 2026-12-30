"""Projection zoom lens with an image inside, 22 elements, 5.03 to 5.53 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d24, d27, d29, d38, d42
    1: (83.73, 8.06, 34.69, 11.2, 5.02064),
    2: (82.73, 1.03, 39.01, 14.91, 5.01244),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17
    1: (-2.2734761, 0.00051985187, 1.9763284e-05, -1.6305565e-06, 3.0348839e-08, 5.6305883e-10, -3.1108009e-11, 1.7790065e-13, 1.3532123e-14, -2.5759774e-16, -1.6410557e-18, 8.3622557e-20, -3.5608932e-22, -8.9313018e-24, 7.8602762e-26, 0.0),
    2: (-8.3360927, 0.00090335021, -0.00016525091, 3.4303311e-05, -4.8667707e-06, 4.7974067e-07, -3.3617036e-08, 1.7071769e-09, -6.3573147e-11, 1.7374002e-12, -3.443918e-14, 4.815521e-16, -4.5008505e-18, 2.5224419e-20, -6.4082871e-23, 0.0),
    9: (0.0, 0.0, -5.506223e-05, 1.5439444e-06, 2.7013108e-07, -2.1089786e-08, -3.824218e-10, 7.8171041e-11, -9.9972509e-13, -9.253888e-14, 2.4215307e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -2.3394386e-20, -4.3592243e-05, 2.1318397e-06, 1.2475666e-07, -1.5925957e-08, 8.0403955e-11, 4.2551823e-11, -9.9859665e-13, -3.8563402e-14, 1.2366715e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, 6.2076349e-20, 4.6376492e-05, -2.8424503e-06, -2.9868101e-07, 2.7173987e-08, 7.1065212e-10, -1.3454636e-10, 1.1031082e-13, 3.7863369e-13, -5.1328606e-15, -6.287876e-16, 1.155717e-17, 5.8558295e-19, -7.9407407e-21, -2.3636099e-22),
    22: (0.0, -1.2588447e-19, 8.1376411e-05, -3.9160856e-06, -2.2716575e-07, 2.3037679e-08, 2.3051617e-10, -6.5025147e-11, 1.3687379e-13, 1.0996107e-13, -6.6708372e-16, -1.098306e-16, 8.0627956e-19, 5.9172521e-20, -3.485125e-22, -1.317465e-23),
}  # fmt: skip


def rows(d24, d27, d29, d38, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-27.2884, 3.6011, 1.491),  # 1
        (-155.3057, 3.3263, None),
        (74.6884, 2.9009, 1.7645),
        (34.6082, 11.0325, None),
        (97.0443, 2.1007, 1.834),  # 5
        (24.2838, 11.8281, None),
        (-1215.4088, 1.6, 1.762),
        (33.0191, 10.6076, None),
        (80.5414, 4.1216, 1.491),
        (62.4747, 8.5693, None),  # 10
        (710.6298, 9.7672, 1.74077),
        (-109.043, 1.0008, None),
        (640.2342, 6.8966, 1.72047),
        (-55.7008, 51.8063, None),
        (51.0008, 8.586, 1.53775),  # 15
        (-60.4841, 2.4114, None),
        (68.4386, 12.8165, 1.55352),
        (-29.756, 1.7552, 1.80518),
        (23.8559, 10.4663, 1.497),
        (-76.555, 12.4259, None),  # 20
        (-58.2522, 5.4379, 1.491),
        (-42.9387, 2.5668, None),
        (80.9403, 8.1645, 1.84666),
        (-103.9712, d24, None),
        (-152.2506, 2.1518, 1.80518),  # 25
        (100.8349, 15.6143, 1.58144),
        (-51.5599, d27, None),
        (88.1919, 8.4662, 1.79952),
        (-210.2631, d29, None),
        (25.1055, 4.5137, 1.83481),  # 30
        (96.7719, 0.7733, None),
        (136.6727, 1.7421, 1.74),
        (17.9608, 9.8264, None),
        (-21.3255, 1.2133, 1.84666),
        (105.706, 9.753, 1.53775),  # 35
        (-28.7597, 2.9745, None),
        (207.9254, 6.4159, 1.53775),
        (-35.6901, d38, None),
        (70.9045, 5.378, 1.89286),
        (-295.0634, 16.0, None),  # 40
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
