"""Zoom lens, 32 elements, 8.5 to 1020.12 mm, f/1.75 to 5.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.43  # no value depends on it

POSITIONS = {  # d12, d19, d25, d30
    1: (3.47, 289.33, 4.21, 2.99),
    2: (154.53, 96.92, 10.3, 38.24),
    3: (194.08, 2.0, 4.5, 99.42),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    13: (1.99852, 2.74335e-07, 1.15677e-06, 9.95673e-08, -2.75064e-08, 4.02226e-09, -3.06848e-10, 6.12079e-12, 9.10515e-13, -8.52506e-14, 3.28486e-15, -6.85632e-17, 1.35261e-18, -3.84859e-20, 5.544e-22),
    21: (12.1093, -2.90901e-08, 2.82183e-07, 1.58196e-09, -5.59441e-11, 1.1062e-12, -2.00796e-14, -1.5073e-15, 9.78964e-17, 5.86871e-20, -6.30815e-20, 1.04584e-22, 1.70834e-23, 1.44467e-25, -4.73901e-27),
    30: (-223.4, 1.70768e-07, 2.77687e-07, -5.73181e-09, 4.69555e-10, -1.3623e-11, 1.39733e-13, 7.92918e-15, -2.98156e-16, -8.14405e-18, 4.58582e-19, 2.06016e-21, -2.25443e-22, -8.57551e-25, 5.80568e-26),
}  # fmt: skip


def rows(d12, d19, d25, d30):
    """Surfaces 1 to 63: radius (0 is flat), thickness, index."""
    return [
        (-2942.188, 6.0, 1.83481),  # 1
        (335.459, 1.8, None),
        (335.066, 23.71, 1.43387),
        (-1057.929, 0.2, None),
        (525.299, 14.68, 1.43387),  # 5
        (-2449.905, 25.25, None),
        (377.042, 20.53, 1.43387),
        (-1365.497, 0.25, None),
        (306.954, 16.16, 1.43387),
        (1716.232, 1.5, None),  # 10
        (188.244, 16.19, 1.43875),
        (408.078, d12, None),
        (-532.824, 2.2, 2.0033),
        (38.132, 11.72, None),
        (-44.546, 1.45, 1.7432),  # 15
        (72.565, 9.77, 1.89286),
        (-46.484, 1.63, None),
        (-41.758, 2.0, 1.883),
        (-152.608, d19, None),
        (152.336, 11.49, 1.72916),  # 20
        (-265.715, 6.62, None),
        (139.888, 13.5, 1.43875),
        (-246.304, 0.5, None),
        (264.094, 2.6, 1.85478),
        (97.106, d25, None),  # 25
        (86.506, 15.39, 1.497),
        (-236.969, 0.5, None),
        (415.877, 2.5, 1.80518),
        (139.362, 7.85, 1.60311),
        (-764.201, d30, None),  # 30
        (0.0, 5.46, None),
        (-100.588, 1.4, 1.883),
        (50.285, 1.36, None),
        (40.817, 3.6, 1.92286),
        (96.042, 4.19, None),  # 35
        (-79.866, 1.7, 1.804),
        (-114.439, 5.0, None),
        (0.0, 17.45, 1.83481),
        (0.0, 1.5, None),
        (471.053, 2.0, 2.001),  # 40
        (61.204, 5.25, None),
        (-154.723, 1.5, 1.883),
        (48.981, 6.45, 1.84666),
        (-66.247, 0.2, None),
        (-246.69, 9.17, 1.43875),  # 45
        (-32.301, 0.2, None),
        (-62.829, 8.38, 1.816),
        (-21.384, 1.5, 2.001),
        (-126.267, 8.68, None),
        (-1310.821, 1.4, 1.83481),  # 50
        (36.358, 7.9, 1.80518),
        (-196.957, 0.28, None),
        (146.796, 7.95, 1.48749),
        (-38.232, 1.62, 2.001),
        (-82.855, 0.99, None),  # 55
        (-132.295, 5.94, 1.60562),
        (-40.442, 0.22, None),
        (109.076, 6.96, 1.64),
        (-47.08, 1.62, 2.001),
        (-140.064, 9.82, None),  # 60
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 12.8, None),  # 63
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
# From surface 60, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[59:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 60, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[59:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 60, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[59:-1])
print(json.dumps(out))
