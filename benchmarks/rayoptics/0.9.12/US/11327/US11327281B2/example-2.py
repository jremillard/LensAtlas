"""Zoom lens, 23 elements, 35 to 139.97 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17, d25, d30, d35, d37, d41
    1: (0.84, 44.1, 0.98, 30.19, 16.26, 14.47, 8.0115),
    2: (6.0, 18.67, 3.38, 24.72, 9.1, 15.83, 37.152671),
    3: (11.16, 1.69, 0.4, 15.82, 1.5, 21.28, 62.970338),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -3.14899e-06, -2.40032e-09, -5.67768e-12, 1.22341e-14, -2.60988e-17),
    35: (0.0, 2.04538e-06, -8.93361e-10, -1.98997e-12, 3.99705e-15, -3.30689e-18),
    38: (0.0, -4.90183e-06, 8.63226e-09, -1.02883e-10, 3.50247e-13, -3.9193e-16),
    39: (0.0, -2.68152e-06, 4.04002e-09, -3.68066e-11, 1.25329e-13, -1.29943e-16),
}  # fmt: skip


def rows(d9, d17, d25, d30, d35, d37, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-536.628, 2.5, 1.90366),  # 1
        (43.687, 15.85, 1.59349),
        (1251.007, 0.15, None),
        (133.159, 5.2, 1.85478),
        (-3274.077, 0.15, None),  # 5
        (70.916, 5.75, 1.72916),
        (274.015, 0.15, None),
        (48.645, 10.15, 1.72916),
        (-1552.696, d9, None),
        (-419.683, 1.55, 1.95375),  # 10
        (24.06, 7.43, None),
        (-85.124, 1.3, 1.90043),
        (40.686, 10.52, 1.8081),
        (-42.061, 0.11, None),
        (-45.127, 1.3, 1.72916),  # 15
        (-1163.193, 2.98, 1.854),
        (-447.305, d17, None),
        (0.0, 0.4, None),
        (89.837, 7.21, 2.0509),
        (-109.514, 0.15, None),  # 20
        (467.92, 4.84, 1.497),
        (-103.489, 1.4, 1.89286),
        (1008.286, 1.21, None),
        (189.964, 5.99, 1.43875),
        (-117.052, d25, None),  # 25
        (-340.95, 1.05, 1.84666),
        (94.078, 2.3, 1.92286),
        (264.828, 6.51, None),
        (-34.781, 1.0, 1.85478),
        (-87.969, d30, None),  # 30
        (61.684, 11.8, 1.43875),
        (-52.128, 0.15, None),
        (60.182, 13.59, 1.497),
        (-36.766, 1.8, 1.854),
        (-82.61, d35, None),  # 35
        (97.73, 1.0, 1.85478),
        (48.957, d37, None),
        (-39.017, 1.7, 1.854),
        (-264.04, 2.34, None),
        (-58.047, 4.95, 1.92286),  # 40
        (-31.487, d41, None),  # 41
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
