"""Zoom lens, 18 elements, 8.296 to 246.424 mm, f/1.97 to 3.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.41  # no value depends on it

POSITIONS = {  # object distance, d8, d17, d25, d30
    1: (1e10, 1.2, 63.022, 28.269, 6.436),
    2: (1e10, 62.369, 1.853, 32.719, 1.986),
    3: (1098.021, 62.369, 1.853, 12.433, 22.272),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    29: (1.1145907, 2.8679714e-06, -1.095788e-05, -3.5613063e-07, 1.5451303e-08, -1.3602114e-09, 2.2619701e-10, -3.3814537e-12, -9.6751377e-13, -7.1121196e-14, 3.1402888e-15, 2.7900935e-16, -4.5998577e-17, 3.8812183e-18, -4.7477895e-19, -5.0396738e-21, 4.698666e-21, 2.3874212e-22, -3.699865e-23),
    30: (-0.13185603, 3.090593e-06, 1.0953787e-05, -1.7256675e-07, -2.971205e-08, 9.4957359e-10, 3.9493946e-10, -8.6662136e-12, -7.210391e-13, -1.3787605e-13, 4.4294181e-16, -7.1682146e-17, 1.6861877e-18, 2.0815345e-18, 1.2507395e-19, 2.0018291e-20, -2.1284843e-21, 1.8869983e-22, -1.8212769e-23),
}  # fmt: skip


def rows(d8, d17, d25, d30):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (171.47932, 2.7, 1.85883),  # 1
        (74.98998, 0.128, None),
        (74.98998, 12.9, 1.43875),
        (-1573.94945, 0.12, None),
        (83.5747, 8.976, 1.43875),  # 5
        (670.31321, 0.12, None),
        (67.30085, 7.223, 1.76382),
        (184.80463, d8, None),
        (82.0324, 1.0, 1.90043),
        (12.54236, 5.609, None),  # 10
        (101.3807, 1.0, 1.9),
        (31.61135, 2.363, None),
        (-62.63329, 4.42, 1.92001),
        (-15.21172, 1.01, 1.90043),
        (97.28165, 0.3, None),  # 15
        (30.64022, 3.014, 1.65002),
        (-182.9145, d17, None),
        (0.0, 3.0, None),
        (24.70003, 2.879, 1.58),
        (47.1156, 4.105, None),  # 20
        (-44.20205, 1.2, 1.516),
        (-47.81037, 18.631, None),
        (60.88251, 6.548, 1.58437),
        (-20.01319, 1.0, 1.90001),
        (-231.05045, d25, None),  # 25
        (-950.99885, 4.62, 1.497),
        (-22.23395, 0.82, 1.89391),
        (-191.47152, 0.12, None),
        (40.91838, 6.875, 1.58313),
        (-23.51121, d30, None),  # 30
        (-21.97169, 6.01, 1.80001),
        (-13.97396, 2.0, 1.91801),
        (-22.23108, 2.0, None),
        (0.0, 30.5, 1.54814),
        (0.0, 15.55, 1.51633),  # 35
        (0.0, 7.55, None),  # 36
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
