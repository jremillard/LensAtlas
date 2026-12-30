"""Projection lens for a television tube, 112.8 mm, F/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d15
    1: (1237.745, 3.4631, 46.895),
    2: (1438.321, 3.8947, 45.5305),
    3: (1866.453, 4.3503, 43.6243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -9.886e-07, -2.6896e-10, 1.2498e-13, -2.5084e-17, 3.6623e-21, -5.9268e-25),
    4: (0.0, -1.4553e-06, 2.8456e-11, 2.1158e-14, 6.3499e-18, -4.6971e-21, 4.9069e-25),
    5: (0.0, -1.6432e-06, -1.747e-10, -2.1052e-14, -1.8528e-17, 1.107e-20, -1.3667e-24),
    6: (0.0, -1.1457e-06, -4.4805e-10, 8.7303e-14, -3.1968e-17, 1.4592e-20, -2.0953e-24),
    14: (0.0, 5.9142e-07, -5.9613e-10, 1.8671e-14, 5.3147e-17, -1.9296e-20, 6.892e-25),
    15: (0.0, 1.2573e-06, -6.2446e-10, 2.0316e-13, -9.9458e-27, 4.9342e-20, -9.8733e-24),
    16: (0.0, -1.5543e-06, 2.4641e-09, -1.4266e-12, 3.3578e-16, 6.7132e-21, -8.1106e-24),
}  # fmt: skip


def rows(d4, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (144.6311, 12.0, 1.62409),  # 1
        (215.9846, 14.48, None),
        (-7999.9995, 8.95, 1.49354),
        (-10000.0, d4, None),
        (81.6517, 9.5, 1.49354),  # 5
        (84.3595, 9.54, None),
        (-278.1134, 5.81, 1.73432),
        (107.8228, 0.04, None),
        (108.1114, 24.02, 1.64129),
        (-175.6724, 0.2, None),  # 10
        (99.2294, 22.43, 1.59142),
        (-262.3674, 5.7, None),
        (INF, 24.92, None),
        (230.5045, 9.0, 1.49354),
        (176.1671, d15, None),  # 15
        (-56.8907, 4.0, 1.49354),
        (-65.0, 8.7, 1.439),
        (INF, 6.5, 1.539),
        (INF, 0.01358, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5309283A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
