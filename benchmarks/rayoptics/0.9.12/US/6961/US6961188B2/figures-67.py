"""Zoom lens with an intermediate image, 7.47 to 2982 mm (399 times), figures 67 to 70. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.37  # no value depends on it

POSITIONS = {  # d8, d15, d22, d55, d63, d67, d70, d72
    1: (3.884, 243.496, 5.292, 1.0, 117.54, 42.175, 14.512, 14.0),
    2: (47.335, 190.547, 14.777, 1.0, 117.54, 42.175, 14.512, 14.0),
    3: (81.309, 145.303, 26.064, 1.0, 117.54, 42.175, 14.512, 14.0),
    4: (107.642, 105.453, 39.6, 1.0, 117.54, 42.175, 14.512, 14.0),
    5: (127.477, 68.586, 56.513, 1.0, 117.54, 42.175, 14.512, 14.0),
    6: (147.901, 39.08, 65.772, 98.702, 30.129, 20.67, 25.727, 14.0),
    7: (156.198, 0.104, 96.339, 111.239, 0.368, 63.421, 0.199, 14.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (-0.01834396, 4.6192051e-09, 2.9277175e-13, -5.3760139e-18, 4.4429222e-22, 0.0),
    10: (0.1385814, -6.1078514e-08, -1.7110958e-12, -1.4298682e-15, -7.3308393e-19, 0.0),
    24: (-0.1283323, -2.7157663e-07, 1.4568941e-10, -1.4055959e-12, 9.7130719e-16, 0.0),
    36: (0.009973727, 3.3999271e-08, 1.4717268e-10, -1.0665963e-13, 6.8463872e-17, 0.0),
    64: (-4.594951, 5.938251e-06, -4.3333569e-09, -2.6412286e-13, 5.0607811e-15, -3.8443669e-18),
    65: (-0.2743554, 1.2036084e-06, 3.8383867e-09, -1.5101902e-11, 2.3291313e-14, -1.3549754e-17),
}  # fmt: skip


def rows(d8, d15, d22, d55, d63, d67, d70, d72):
    """Surfaces 1 to 72: radius (0 is flat), thickness, index."""
    return [
        (1018.78, 15.0, 1.90135),  # 1
        (277.432, 28.775, None),
        (523.118, 37.5, 1.497),
        (-634.022, 1.5, None),
        (323.39, 30.0, 1.497),  # 5
        (-2096.922, -0.001, None),
        (177.503, 27.0, 1.497),
        (667.737, d8, None),
        (363.133, 6.0, 1.7725),
        (84.56, 23.084, None),  # 10
        (-1731.87, 4.5, 1.7725),
        (117.736, 21.933, None),
        (-68.241, 4.672, 1.7725),
        (1396.861, 11.28, 1.92286),
        (-123.171, d15, None),  # 15
        (-351.922, 21.562, 1.497),
        (-87.96, 0.75, None),
        (670.19, 25.507, 1.6405),
        (-96.809, 4.5, 1.80518),
        (-253.794, 18.318, None),  # 20
        (112.307, 6.052, 1.48749),
        (345.143, d22, None),
        (0.0, 6.066, None),
        (-49.612, 4.5, 1.62014),
        (45.951, 6.491, 1.69895),  # 25
        (149.306, 8.138, None),
        (-53.675, 2.556, 1.62014),
        (-436.714, 15.264, 1.68893),
        (-53.001, 30.067, None),
        (96.369, 40.439, 1.497),  # 30
        (-47.937, 4.5, 1.874),
        (-65.887, 0.018, None),
        (314.723, 4.5, 1.874),
        (44.98, 33.625, 1.43875),
        (-197.211, 62.647, None),  # 35
        (59.624, 15.0, 1.43875),
        (-45862.25, 62.567, None),
        (0.0, 2.0, None),
        (-250.0, 2.0, 1.7725),
        (38.6, 21.997, None),  # 40
        (-42.668, 3.012, 1.7847),
        (78.619, 20.849, 1.71299),
        (-54.572, 0.25, None),
        (701.714, 11.34, 1.71299),
        (-96.232, 0.25, None),  # 45
        (153.694, 14.173, 1.71299),
        (-120.652, 0.25, None),
        (57.764, 24.753, 1.744),
        (-654.45, 3.706, 1.80518),
        (36.175, 17.533, None),  # 50
        (126.517, 2.5, 1.84666),
        (123.911, 5.0, 1.60311),
        (-269.378, 0.2, None),
        (119.317, 5.0, 1.63854),
        (249.395, d55, None),  # 55
        (77.473, 2.5, 1.834),
        (24.795, 8.736, None),
        (-17.88, 2.0, 1.83481),
        (-73.667, 1.561, None),
        (-68.965, 7.0, 1.84666),  # 60
        (-23.62, 0.2, None),
        (-39.257, 2.0, 1.804),
        (-73.267, d63, None),
        (40.9, 24.089, 1.58313),
        (-82.736, 0.2, None),  # 65
        (68.814, 3.0, 1.84666),
        (33.834, d67, None),
        (47.963, 12.055, 1.51633),
        (-38.097, 8.0, 1.80518),
        (-61.203, d70, None),  # 70
        (0.0, 11.874, 1.51633),
        (0.0, d72, None),  # 72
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
print(json.dumps(out))
