"""Wide projection zoom with an intermediate image, 7.28 to 7.83 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1066.0  # of the object

POSITIONS = {  # d30, d36, d45, d51, d53
    1: (38.9837, 2.0, 6.2936, 15.32, 1.0164),
    2: (35.3568, 5.6269, 6.2335, 15.38, 1.01584),
    3: (31.2138, 9.7698, 6.1191, 15.4944, 1.01552),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -2.65067e-06, 4.62668e-07, 1.02356e-09, -5.8133e-11, 8.20273e-14, 6.76604e-15, 2.18048e-17, -5.71783e-19),
    2: (-0.955907, 0.0, -1.80425e-06, 0.0, 9.3443e-11, 0.0, 9.19265e-15, 0.0, -1.18438e-18),
    9: (0.0, 0.0, 4.18656e-06, 0.0, 4.74295e-08, 0.0, -1.07013e-09, 0.0, 0.0),
    10: (0.0, 0.0, 2.35037e-05, 0.0, 7.58692e-08, 0.0, -4.2568e-10, 0.0, 0.0),
    33: (0.0, 0.0, 9.60708e-06, 0.0, -8.51152e-09, 0.0, 4.75793e-12, 0.0, 0.0),
    34: (0.0, 0.0, 9.30721e-06, 0.0, -5.66264e-09, 0.0, 2.3685e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (165.066, 10.0, 1.5094),  # 1
        (37.2664, 28.6635, None),
        (59.9223, 3.0, 1.834),
        (30.0574, 6.0697, None),
        (40.7612, 2.0, 1.8042),  # 5
        (23.4779, 24.5101, None),
        (169.5258, 4.4509, 1.497),
        (-232.4735, 2.2155, None),
        (-21.4167, 2.4836, 1.58699),
        (-21.4006, 0.2, None),  # 10
        (-49.109, 7.0808, 1.497),
        (-16.9406, 0.2, None),
        (-22.4962, 2.5, 1.86966),
        (-441.9332, 0.4948, None),
        (-218.6893, 10.0706, 1.497),  # 15
        (-27.2059, 0.2, None),
        (-181.8932, 7.5236, 1.48749),
        (-50.6087, 4.9813, None),
        (212.1333, 10.0, 1.497),
        (-103.2661, 53.3379, None),  # 20
        (89.0637, 14.0, 1.8042),
        (-3267.8936, 0.2, None),
        (43.6642, 13.0358, 1.92286),
        (68.225, 24.3749, None),
        (-126.5943, 3.0, 1.7725),  # 25
        (46.1128, 12.9237, None),
        (-46.423, 2.5, 1.62041),
        (153.2203, 14.3826, None),
        (4963.7042, 17.0, 1.8042),
        (-51.4322, d30, None),  # 30
        (92.9509, 6.0315, 1.72916),
        (-730.3163, 31.2549, None),
        (-31.491, 13.9277, 1.58699),
        (594.7061, 0.2, None),
        (63.959, 10.3609, 1.437),  # 35
        (-34.5677, d36, None),
        (29.8928, 7.0526, 1.5927),
        (1341.8637, 0.2, None),
        (0.0, 0.2132, None),
        (757.6653, 2.0, 1.65844),  # 40
        (25.5137, 19.3308, None),
        (-37.7197, 2.0, 1.673),
        (74.9553, 0.3162, None),
        (79.9912, 8.206, 1.437),
        (-37.3167, d45, None),  # 45
        (63.0697, 9.9192, 1.497),
        (-99.1732, 0.2, None),
        (55.9426, 2.5, 1.58144),
        (36.0377, 4.8346, None),
        (43.0973, 14.7057, 1.437),  # 50
        (-89.0482, d51, None),
        (0.0, 41.75, 1.5168),
        (0.0, d53, None),  # 53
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
