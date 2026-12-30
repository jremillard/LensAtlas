"""Zoom lens, 28 elements, 4.3 to 55.9 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.21  # no value depends on it

POSITIONS = {  # d20, d29, d32, d53
    1: (0.47, 42.08, 9.0, 4.98446),
    2: (18.18, 21.91, 11.46, 4.981015),
    3: (43.93, 6.57, 1.05, 4.977252),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (205.5, -6.652e-06, 2.954e-06, -3.656e-08, -3.319e-10, 7.85e-12, -2.496e-13, 1.284e-14, -1.174e-16, -2.292e-18, 2.355e-20),
    10: (-2.054, 3.322e-06, -6.412e-08, 2.331e-09, 8.889e-12, -1.268e-11, 2.364e-13, 5.596e-15, -4.795e-17, -7.723e-18, 5.411e-21),
    18: (0.5658, -3.064e-06, 1.01e-07, -2.065e-09, -1.051e-11, 1.022e-12, 1.435e-14, -9.169e-16, -2.295e-17, 6.727e-19, 1.545e-20),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (674.4, 2.7, 1.7725),  # 1
        (32.7, 16.62, None),
        (135.26, 1.85, 1.816),
        (53.23, 13.76, None),
        (-88.38, 1.75, 1.816),  # 5
        (-283.44, 1.3, None),
        (124.37, 8.08, 1.80518),
        (-307.15, 0.58, None),
        (1538.27, 8.8, 1.48749),
        (-64.23, 7.88, None),  # 10
        (321.44, 9.74, 1.497),
        (-64.54, 1.65, 1.883),
        (-139.13, 1.25, None),
        (174.21, 1.65, 2.0033),
        (54.83, 11.19, 1.497),  # 15
        (-234.2, 0.2, None),
        (217.33, 7.92, 1.60311),
        (-103.02, 0.2, None),
        (85.96, 7.83, 1.5924),
        (-203.02, d20, None),  # 20
        (47.99, 0.75, 1.883),
        (14.9, 2.65, None),
        (46.57, 0.75, 1.883),
        (25.79, 3.62, None),
        (-34.3, 4.75, 1.80518),  # 25
        (-11.52, 0.8, 1.883),
        (-205.25, 0.2, None),
        (46.22, 2.42, 1.71736),
        (-162.88, d29, None),
        (-29.47, 0.75, 1.755),  # 30
        (43.39, 2.17, 1.8081),
        (-545.39, d32, None),
        (0.0, 1.4, None),
        (522.34, 3.56, 1.58913),
        (-50.33, 0.2, None),  # 35
        (99.96, 3.3, 1.51742),
        (-100.81, 0.2, None),
        (53.61, 6.99, 1.51823),
        (-33.02, 1.2, 1.883),
        (-256.73, 28.0, None),  # 40
        (483.49, 4.38, 1.51742),
        (-37.34, 3.64, None),
        (969.51, 1.2, 1.883),
        (21.43, 6.58, 1.51823),
        (-204.64, 0.24, None),  # 45
        (38.54, 7.45, 1.48749),
        (-18.73, 1.2, 1.883),
        (-414.3, 0.7, None),
        (70.32, 5.97, 1.51633),
        (-27.97, 4.0, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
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
print(json.dumps(out))
