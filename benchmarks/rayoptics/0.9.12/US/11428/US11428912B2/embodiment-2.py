"""Zoom lens, 27 elements, 4.43 to 60.25 mm, f/1.86 to 2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36
EPD = 0.22  # no value depends on it

POSITIONS = {  # d21, d23, d30, d33, d35
    1: (0.65, 7.72, 38.43, 12.64, 9.11),
    2: (47.69, 4.19, 3.04, 12.13, 1.5),
    3: (53.48, 4.48, 3.77, 2.26, 4.56),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 1.03502e-05, 4.46936e-06, -1.8983e-07, 1.10306e-08, -3.02435e-10, 7.77566e-12, -1.1767e-12, 9.49062e-14, -4.11432e-15, 1.11184e-16, -1.90014e-18, 1.85247e-20, -7.3203e-23, -6.48312e-26),
    3: (0.0, -8.98227e-06, -2.17856e-06, 4.24261e-07, -7.40025e-08, 9.13249e-09, -7.11833e-10, 3.03419e-11, -3.23357e-13, -3.27278e-14, 1.59755e-15, -1.78779e-17, -6.49135e-19, 2.23441e-20, -2.05926e-22),
    10: (0.0, -2.93337e-06, 9.95672e-07, -1.75957e-08, 1.32461e-08, -2.62528e-09, 2.69099e-10, -1.43267e-11, 2.06572e-13, 1.68324e-14, -7.70103e-16, -4.87745e-18, 1.06094e-18, -2.6636e-20, 2.20738e-22),
    34: (-14.0561, 0.0, 1.35169e-06, 0.0, -4.55878e-09, 0.0, 2.86122e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d23, d30, d33, d35):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (1624.476, 2.5, 1.83481),  # 1
        (30.683, 17.72, None),
        (209.362, 2.0, 1.83481),
        (101.378, 9.95, None),
        (-82.998, 1.8, 1.83481),  # 5
        (-268.382, 0.15, None),
        (96.811, 4.08, 1.92286),
        (323.506, 1.59, None),
        (154.148, 8.11, 1.603),
        (-109.799, 4.44, None),  # 10
        (-446.979, 8.23, 1.43387),
        (-52.841, 0.13, None),
        (-52.249, 1.7, 1.8),
        (-99.753, 0.18, None),
        (136.809, 1.7, 1.9165),  # 15
        (51.311, 13.7, 1.43875),
        (-134.517, 0.4, None),
        (9191.253, 8.2, 1.43387),
        (-70.101, 0.4, None),
        (101.328, 7.96, 1.76385),  # 20
        (-205.67, d21, None),
        (99.719, 0.7, 2.001),
        (17.675, d23, None),
        (-50.857, 0.7, 1.43875),
        (72.793, 2.07, None),  # 25
        (-173.604, 5.44, 1.85478),
        (-14.028, 0.7, 1.883),
        (138.641, 0.21, None),
        (38.506, 3.34, 1.64769),
        (-217.686, d30, None),  # 30
        (-33.587, 0.8, 1.72916),
        (59.573, 2.29, 1.84666),
        (-23892.61, d33, None),
        (67.598, 6.49, 1.58913),
        (-48.45, d35, None),  # 35
        (0.0, 1.24, None),
        (140.001, 5.63, 1.51742),
        (-41.749, 1.0, 1.83481),
        (-148.201, 35.5, None),
        (64.636, 5.42, 1.6398),  # 40
        (-50.346, 1.66, None),
        (-97.093, 0.9, 1.883),
        (28.411, 5.23, 1.48749),
        (-134.553, 0.2, None),
        (64.009, 7.67, 1.43875),  # 45
        (-21.313, 0.9, 2.001),
        (-55.457, 0.13, None),
        (145.976, 5.25, 1.48749),
        (-32.459, 4.0, None),
        (0.0, 33.0, 1.60859),  # 50
        (0.0, 13.2, 1.5168),
        (0.0, 7.45, None),  # 52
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
