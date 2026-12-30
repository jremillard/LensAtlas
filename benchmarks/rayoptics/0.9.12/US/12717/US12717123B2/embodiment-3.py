"""Zoom lens, 29 elements, 8.2 to 1147.98 mm, f/1.77 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d19, d25, d30
    1: (3.67, 289.44, 15.11, 2.9),
    2: (183.4, 65.94, 13.5, 48.27),
    3: (195.07, 2.0, 2.71, 111.34),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    13: (-1.98003, 2.41302e-07, 2.20198e-06, -3.66593e-08, 2.51518e-08, -6.34925e-09, 8.03825e-10, -5.4796e-11, 1.5767e-12, 3.59373e-14, -4.66646e-15, 1.67667e-16, -2.78721e-18, 1.19221e-20, 1.80718e-22),
    21: (0.794738, -9.36022e-08, 3.90977e-07, 9.57405e-09, -1.66736e-09, 1.50044e-10, -7.36421e-12, 1.2881e-13, 6.31669e-15, -4.88837e-16, 1.52958e-17, -2.68027e-19, 2.58533e-21, -1.0751e-23, -3.23171e-28),
    29: (-1.8647, -5.92818e-07, -1.88288e-07, -6.42825e-08, 1.02042e-08, -9.73542e-10, 5.62942e-11, -2.05372e-12, 5.40989e-14, -1.63236e-15, 6.52653e-17, -2.05465e-18, 3.92509e-20, -4.02843e-22, 1.70284e-24),
}  # fmt: skip


def rows(d12, d19, d25, d30):
    """Surfaces 1 to 56: radius (0 is flat), thickness, index."""
    return [
        (-2640.787, 6.0, 1.83481),  # 1
        (336.021, 1.5, None),
        (333.782, 24.22, 1.43387),
        (-982.483, 0.2, None),
        (572.375, 14.77, 1.43387),  # 5
        (-1669.583, 24.51, None),
        (366.303, 19.18, 1.43387),
        (-2715.734, 0.25, None),
        (294.365, 18.26, 1.43387),
        (2906.754, 1.6, None),  # 10
        (189.946, 15.8, 1.43387),
        (408.286, d12, None),
        (-341.785, 2.2, 2.0033),
        (34.515, 10.27, None),
        (-46.098, 1.45, 1.8061),  # 15
        (48.098, 11.91, 1.89286),
        (-45.986, 1.41, None),
        (-37.502, 2.0, 1.83481),
        (-115.875, d19, None),
        (101.863, 12.07, 1.76385),  # 20
        (-775.375, 3.25, None),
        (195.252, 13.4, 1.43875),
        (-146.652, 0.85, None),
        (253.827, 2.5, 1.85478),
        (81.675, d25, None),  # 25
        (79.787, 14.31, 1.497),
        (-369.567, 2.6, 1.84666),
        (1334.585, 0.2, None),
        (223.959, 9.17, 1.53775),
        (-153.782, d30, None),  # 30
        (0.0, 2.87, None),
        (-377.94, 1.4, 1.883),
        (36.203, 0.78, None),
        (30.54, 5.35, 1.8081),
        (204.91, 3.5, None),  # 35
        (-77.957, 1.5, 1.883),
        (193.909, 9.11, None),
        (-301.472, 1.5, 1.8919),
        (39.221, 3.85, 1.84666),
        (138.609, 5.3, None),  # 40
        (-80.184, 1.5, 1.883),
        (137.813, 8.33, 1.51742),
        (-29.801, 10.33, None),
        (59.065, 5.04, 1.53172),
        (-116.981, 1.4, None),  # 45
        (-68.241, 1.5, 1.8919),
        (36.062, 7.24, 1.48749),
        (-89.814, 0.2, None),
        (104.175, 7.19, 1.51633),
        (-36.575, 1.5, 1.883),  # 50
        (-82.065, 0.2, None),
        (78.404, 6.28, 1.54814),
        (-52.54, 10.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),  # 55
        (0.0, 12.99, None),  # 56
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
