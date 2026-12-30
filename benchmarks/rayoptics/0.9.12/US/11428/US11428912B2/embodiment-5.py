"""Zoom lens, 27 elements, 4.43 to 60.25 mm, f/1.86 to 2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 37
EPD = 0.22  # no value depends on it

POSITIONS = {  # d21, d30, d32, d34, d36
    1: (0.64, 36.66, 2.99, 17.36, 8.3),
    2: (42.7, 2.73, 2.89, 16.13, 1.5),
    3: (48.74, 3.91, 2.15, 2.11, 9.04),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 1.967e-05, 3.6228e-06, -1.65225e-07, 1.07634e-08, -3.05632e-10, 7.77615e-12, -1.17448e-12, 9.49473e-14, -4.11462e-15, 1.11167e-16, -1.90023e-18, 1.85189e-20, -7.32295e-23, -6.09937e-26),
    3: (0.0, -1.39573e-05, -2.05168e-06, 4.24389e-07, -7.43153e-08, 9.14976e-09, -7.11008e-10, 3.03043e-11, -3.24318e-13, -3.27332e-14, 1.59804e-15, -1.77971e-17, -6.5089e-19, 2.23061e-20, -2.04876e-22),
    10: (0.0, -3.6768e-06, 1.23091e-06, -2.23995e-08, 1.39417e-08, -2.66232e-09, 2.71078e-10, -1.44132e-11, 2.07837e-13, 1.68301e-14, -7.68131e-16, -4.84886e-18, 1.05198e-18, -2.6371e-20, 2.18702e-22),
    35: (-14.1109, 0.0, 2.91663e-06, 0.0, -5.45057e-09, 0.0, 3.22937e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d30, d32, d34, d36):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (5608.139, 2.5, 1.83481),  # 1
        (31.331, 17.03, None),
        (154.941, 2.0, 1.83481),
        (89.851, 9.92, None),
        (-98.714, 1.8, 1.83481),  # 5
        (-668.999, 0.15, None),
        (94.656, 4.22, 1.92286),
        (320.08, 1.66, None),
        (159.61, 8.55, 1.603),
        (-95.256, 4.4, None),  # 10
        (-515.967, 7.88, 1.43387),
        (-54.044, 0.17, None),
        (-53.124, 1.7, 1.8),
        (-112.346, 0.18, None),
        (161.906, 1.7, 1.9165),  # 15
        (53.144, 13.31, 1.43875),
        (-119.869, 0.4, None),
        (601.933, 8.74, 1.43387),
        (-69.96, 0.4, None),
        (104.022, 8.25, 1.76385),  # 20
        (-165.165, d21, None),
        (93.594, 0.7, 2.001),
        (17.271, 3.65, None),
        (-153.055, 0.7, 1.43875),
        (44.34, 2.63, None),  # 25
        (-121.391, 5.64, 1.85478),
        (-13.691, 0.7, 1.883),
        (107.566, 0.21, None),
        (36.21, 2.96, 1.64769),
        (-177.327, d30, None),  # 30
        (-37.668, 0.8, 1.72916),
        (56.081, d32, None),
        (65.312, 2.48, 1.84666),
        (-459.929, d34, None),
        (67.709, 5.84, 1.58913),  # 35
        (-80.01, d36, None),
        (0.0, 1.0, None),
        (112.906, 5.45, 1.51742),
        (-49.076, 1.0, 1.83481),
        (-217.557, 35.5, None),  # 40
        (54.825, 5.53, 1.6398),
        (-55.707, 1.65, None),
        (-98.88, 0.9, 1.883),
        (27.935, 5.54, 1.48749),
        (-102.404, 0.2, None),  # 45
        (69.714, 7.57, 1.43875),
        (-21.216, 0.9, 2.001),
        (-62.919, 0.13, None),
        (142.218, 5.45, 1.48749),
        (-31.118, 4.0, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, 7.45, None),  # 53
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
