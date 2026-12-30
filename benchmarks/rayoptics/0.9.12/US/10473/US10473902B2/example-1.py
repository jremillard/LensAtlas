"""Projection zoom lens, 21 elements, 8.05 to 8.1 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d6, d8, d12
    1: (10.131, 30.753, 6.799, 46.498),
    2: (10.502, 30.906, 6.792, 45.981),
    3: (9.612, 30.521, 6.81, 47.238),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-40.3041, 0.00120977, 8.08099e-05, 1.81947e-06, -6.08259e-08, 3.77293e-10, 4.46022e-12, -2.31166e-14, -2.40212e-16, -1.0055e-18, -5.42041e-21, -4.47977e-23, 3.29487e-24, 6.50421e-26, -3.50534e-28, 1.0278e-30, -2.69961e-32, -2.74931e-34, -1.01711e-35, 3.65811e-38),
    2: (3.4247, 0.003642, 0.000166092, -1.87829e-07, -7.33706e-09, -5.8283e-11, -7.59351e-12, -1.48726e-13, -2.03262e-15, -1.78149e-17, -1.4406e-20, 5.19308e-21, 1.68675e-22, 3.45783e-24, 4.9522e-26, 6.63467e-28, 7.58685e-30, -1.85169e-32, -5.85377e-33, -2.02698e-34),
    15: (34.5621, 0.0, 0.0, -5.3928e-06, 0.0, -5.11825e-09, 0.0, -3.05157e-12, 0.0, -6.60415e-14, 0.0, 2.41466e-17, 0.0, -1.87073e-31, 0.0, 1.31825e-21, 0.0, -5.23374e-24, 0.0, 1.14118e-27),
    16: (-0.0931, 0.0, 0.0, 2.64522e-07, 0.0, 4.20931e-09, 0.0, 2.78103e-12, 0.0, -4.8685e-14, 0.0, 3.16672e-17, 0.0, -1.86341e-31, 0.0, 4.6058e-21, 0.0, -2.32077e-23, 0.0, 2.56724e-26),
    23: (-62.2625, 0.0, 0.0, 1.52405e-06, 0.0, -1.37179e-09, 0.0, -3.72776e-13, 0.0, 3.47591e-16, 0.0, 1.65952e-19, 0.0, -3.1262e-23, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    24: (-3.4895, 0.0, 0.0, 3.83114e-06, 0.0, -2.54199e-09, 0.0, 1.88975e-13, 0.0, 3.03512e-16, 0.0, 7.37803e-21, 0.0, 5.47911e-23, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    27: (-9.7144, 0.0, 0.0, 1.17568e-05, 0.0, -9.36248e-09, 0.0, 3.63538e-12, 0.0, -8.79099e-16, 0.0, 2.17155e-19, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    28: (-0.0643, 0.0, 0.0, 1.16727e-05, 0.0, -8.00838e-09, 0.0, 4.00574e-13, 0.0, 1.04775e-15, 0.0, 8.91214e-21, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d12):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-75.989, 5.5, 1.5094),  # 1
        (112.662, d2, None),
        (60.275, 3.8, 1.83481),
        (33.168, 14.278, None),
        (68.899, 3.2, 1.804),  # 5
        (23.577, d6, None),
        (-27.497, 3.2, 1.83481),
        (-148.796, d8, None),
        (-86.903, 14.15, 1.8061),
        (-40.744, 0.2, None),  # 10
        (118.453, 9.39, 1.804),
        (-187.435, d12, None),
        (30.36, 10.02, 1.497),
        (-126.045, 0.509, None),
        (116.851, 2.5, 1.8061),  # 15
        (26.764, 3.065, None),
        (40.741, 21.83, 1.437),
        (-26.136, 0.528, None),
        (-29.159, 2.87, 1.90366),
        (93.799, 1.385, None),  # 20
        (70.804, 12.93, 1.437),
        (-47.24, 45.0, None),
        (309.297, 10.96, 1.51633),
        (-58.426, 84.359, None),
        (187.026, 12.03, 1.92286),  # 25
        (-325.921, 77.653, None),
        (135.895, 3.8, 1.51633),
        (61.542, 35.945, None),
        (-566.992, 5.79, 1.84666),
        (-108.611, 50.159, None),  # 30
        (48.5376, 8.76, 1.43875),
        (-94.92, 0.786, None),
        (82.104, 4.24, 1.497),
        (-1661.363, 2.376, None),
        (-108.16, 1.7, 1.80518),  # 35
        (41.885, 2.829, None),
        (279.108, 3.65, 1.497),
        (-90.589, 52.555, None),
        (-188.487, 5.77, 1.92286),
        (-60.096, 0.2, None),  # 40
        (47.639, 4.67, 1.62299),
        (69.997, 10.0, None),
        (0.0, 45.0, 1.51633),
        (0.0, 13.312, None),  # 44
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
                coefs=[0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
out["f_rear"] = None  # this program cannot calculate it
print(json.dumps(out))
