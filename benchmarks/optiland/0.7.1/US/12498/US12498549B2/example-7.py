"""Zoom lens, 18 elements, 8.212 to 238.048 mm, f/1.97 to 3.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.41  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d17, d25, d30
    1: (INF, 1.224, 10.0, 65.491, 32.743, 4.901),
    2: (INF, 64.158, 8.916, 3.64, 35.614, 2.03),
    3: (1288.562, 64.158, 8.916, 3.64, 14.646, 22.998),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    29: (1.1145907, 2.8679714e-06, -6.6468821e-06, -5.6203964e-07, 1.169432e-08, 3.0733374e-10, 3.6873481e-11, -2.1274713e-11, 6.0673083e-13, -7.5210374e-14, 8.8812438e-16, 5.4876776e-16, -2.0502418e-17, 8.2884732e-19, -3.2317164e-19, -9.9871289e-21, 2.5398564e-21, 3.1834326e-23, -9.8286706e-24),
    30: (-0.13185603, 3.090593e-06, 4.668257e-06, -3.2785454e-07, 8.5117117e-09, -1.3210949e-09, 6.0539607e-11, -1.0622385e-11, -3.978113e-13, 4.7178548e-14, -1.7169717e-15, 1.0724061e-16, 9.2916351e-18, -1.0913078e-18, -1.398221e-19, -2.3364846e-21, -9.3493105e-22, 2.3354419e-22, -1.0233125e-23),
}  # fmt: skip


def rows(d8, d10, d17, d25, d30):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (201.81525, 2.8, 1.85883),  # 1
        (80.38342, 0.404, None),
        (80.38342, 11.388, 1.43875),
        (-998.59165, 0.12, None),
        (88.43534, 7.75, 1.53398),  # 5
        (559.19601, 0.12, None),
        (72.86754, 6.435, 1.75215),
        (202.7522, d8, None),
        (209.50442, 1.0, 1.91401),
        (17.16774, d10, None),  # 10
        (41.66685, 1.0, 1.89999),
        (19.40524, 3.49, None),
        (-79.77365, 5.783, 1.94595),
        (-14.03268, 1.023, 1.89997),
        (87.42456, 0.446, None),  # 15
        (28.61201, 3.207, 1.55925),
        (2121.51382, d17, None),
        (INF, 5.905, None),
        (47.29026, 5.009, 1.88075),
        (-58.69602, 1.685, None),  # 20
        (-43.03722, 2.0, 1.80155),
        (36.19003, 6.866, 1.497),
        (-28.37946, 1.611, None),
        (-31.88883, 1.011, 1.79976),
        (-85.66722, d25, None),  # 25
        (304.68086, 4.506, 1.497),
        (-27.30314, 1.987, 1.89102),
        (-201.98498, 0.895, None),
        (55.50131, 7.135, 1.58313),
        (-28.54981, d30, None),  # 30
        (-28.55498, 5.909, 1.61706),
        (-17.93097, 2.0, 1.90944),
        (-24.83134, 2.0, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),  # 35
        (INF, 8.429, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12498549B2/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
