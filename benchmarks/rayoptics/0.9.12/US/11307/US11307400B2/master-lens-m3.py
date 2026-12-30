"""Zoom lens, 26 elements, 8.6 to 601.79 mm, f/1.8 to 3.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 27
EPD = 0.43  # no value depends on it

POSITIONS = {  # d10, d17, d26, d51
    1: (3.03, 279.71, 3.0, 17.997282),
    2: (178.18, 41.91, 65.65, 17.999885),
    3: (184.56, 15.69, 85.49, 18.024619),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    11: (-2611290.0, -7.41007e-07, 1.14924e-06, -2.86209e-08, -4.20242e-10, 4.68402e-11, 7.0605e-12, -6.67517e-13, 1.71748e-14, -2.87644e-16, -3.95143e-18, 1.44174e-18, -2.50492e-20, -1.26241e-21, 2.74832e-23),
    19: (-8091.96, -1.02923e-07, 2.7061e-07, -2.58308e-08, 1.07566e-09, -1.15844e-11, -3.82716e-14, 3.14187e-15, -1.89869e-16, 2.64931e-18, 1.74435e-20, 8.56747e-22, -2.31461e-23, -2.81713e-25, 5.87253e-27),
    25: (69.2275, 7.06566e-07, -4.53959e-07, -1.77804e-08, -6.59771e-11, 3.13155e-11, -3.55842e-13, 8.81552e-16, -1.48669e-16, -1.46851e-17, 8.98957e-20, 1.62371e-21, 6.50522e-22, -1.37737e-23, 1.24233e-26),
}  # fmt: skip


def rows(d10, d17, d26, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (1571.4108, 5.9147, 1.90366),  # 1
        (361.49107, 3.12774, None),
        (389.83081, 20.85424, 1.43387),
        (-1519.13423, 25.29053, None),
        (379.38765, 19.39696, 1.43387),  # 5
        (-1690.05989, 0.24645, None),
        (270.37586, 20.45891, 1.43387),
        (5840.43446, 1.18294, None),
        (190.77797, 14.41139, 1.5924),
        (365.5447, d10, None),  # 10
        (11015.73263, 2.2, 2.0033),
        (41.06524, 10.48694, None),
        (-62.37712, 1.4, 1.882997),
        (65.17588, 9.87631, 1.95906),
        (-89.08747, 2.72138, None),  # 15
        (-51.90853, 1.6, 1.834),
        (-103.31988, d17, None),
        (115.18501, 11.58196, 1.59201),
        (-2087.69083, 0.5, None),
        (142.75791, 13.07896, 1.59201),  # 20
        (-231.65488, 0.2, None),
        (122.79297, 2.5, 1.805181),
        (57.71667, 18.11494, 1.43387),
        (-564.23367, 0.5, None),
        (364.24571, 6.50233, 1.496999),  # 25
        (-414.83534, d26, None),
        (0.0, 5.88842, None),
        (-147.17199, 1.4, 1.816),
        (46.92367, 1.05463, None),
        (37.30299, 4.69145, 1.808095),  # 30
        (420.50067, 3.36958, None),
        (-76.04681, 1.4, 1.882997),
        (191.16999, 11.3, None),
        (-41.22296, 1.77937, 1.651597),
        (580.47197, 3.52067, 1.805181),  # 35
        (-156.414, 6.45739, None),
        (-103.33214, 5.70591, 1.701536),
        (-53.97854, 10.53, None),
        (-216.19358, 4.48509, 1.501372),
        (-43.97315, 0.74039, None),  # 40
        (-72.58508, 1.30098, 1.882997),
        (61.01087, 9.51251, 1.501372),
        (-35.67912, 0.1998, None),
        (96.2722, 8.68658, 1.496999),
        (-31.82223, 1.70169, 1.882997),  # 45
        (-176.14343, 2.14479, None),
        (50.4591, 8.13736, 1.48749),
        (-79.7511, 5.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),  # 50
        (0.0, d51, None),  # 51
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
