"""Wide projection zoom with an intermediate image, 7.25 to 7.77 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1065.7157  # of the object

POSITIONS = {  # d30, d36, d45, d51, d53
    1: (79.3276, 2.0, 2.8841, 15.32, 1.007),
    2: (76.2376, 5.0899, 2.8449, 15.3591, 1.01971),
    3: (72.7297, 8.5979, 2.743, 15.461, 1.02522),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.000128353, -2.64195e-07, -6.74969e-08, 1.81712e-09, -1.58164e-11, -6.22311e-14, 2.0674e-15, -1.04375e-17),
    2: (-0.82652, 0.000167017, -3.90151e-06, 4.01101e-09, 8.36718e-11, -1.92652e-12, 3.11135e-14, 6.71471e-16, -8.69102e-18),
    9: (0.0, 0.0, -2.79259e-05, 0.0, -9.86305e-08, 0.0, -4.35015e-11, 0.0, -3.54848e-12),
    10: (0.0, 0.0, 6.83358e-06, 0.0, 5.05887e-09, 0.0, 4.34142e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (1559.7274, 10.0, 1.5094),  # 1
        (49.9302, 21.3046, None),
        (62.8102, 3.5, 1.8042),
        (34.7001, 8.9013, None),
        (56.7302, 2.5, 1.8042),  # 5
        (26.0754, 23.4646, None),
        (-45.65, 9.5826, 1.8042),
        (-43.9698, 10.5944, None),
        (-26.7937, 9.9832, 1.51633),
        (-17.0196, 0.2, None),  # 10
        (-48.2074, 6.6387, 1.497),
        (-23.2244, 0.2, None),
        (-24.1124, 2.5, 1.86966),
        (-390.2152, 0.2755, None),
        (-310.3381, 10.9267, 1.497),  # 15
        (-32.5425, 3.5405, None),
        (-327.9845, 12.3147, 1.497),
        (-44.9282, 52.7272, None),
        (112.9922, 12.9366, 1.92286),
        (-242.5618, 1.077, None),  # 20
        (34.6408, 10.2005, 1.92286),
        (47.226, 7.8755, None),
        (175.2687, 2.641, 1.8042),
        (40.672, 17.6921, None),
        (-99.4043, 5.0972, 1.738),  # 25
        (-58.4602, 1.187, None),
        (-48.5209, 4.0, 1.755),
        (112.5287, 24.316, None),
        (-103.3263, 9.7359, 1.86966),
        (-46.3509, d30, None),  # 30
        (628.1895, 14.5751, 1.59282),
        (-52.01, 1.9302, None),
        (-50.2017, 1.5, 1.5927),
        (-118.8593, 0.2, None),
        (119.3412, 4.0628, 1.497),  # 35
        (-609.8011, d36, None),
        (39.1535, 4.637, 1.5927),
        (78.9445, 7.4719, None),
        (0.0, 5.0695, None),
        (83.2061, 1.5, 1.5168),  # 40
        (25.3336, 19.5683, None),
        (-35.3192, 1.5, 1.738),
        (314.0218, 0.2359, None),
        (317.7216, 6.9032, 1.437),
        (-39.1095, d45, None),  # 45
        (77.9281, 10.1488, 1.497),
        (-66.688, 4.5892, None),
        (52.7313, 2.5, 1.673),
        (38.0544, 2.4357, None),
        (43.582, 13.9489, 1.437),  # 50
        (-89.6058, d51, None),
        (0.0, 41.779, 1.5168),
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
