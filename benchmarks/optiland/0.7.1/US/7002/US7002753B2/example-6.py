"""Projection lens for a rear projection monitor, 84.34 mm F/4, example 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 440.474  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.7965e-06, -1.0343e-09, 3.8482e-13, 3.9158e-17, -1.0648e-19, 3.1223e-23),
    2: (-0.039547, 7.7923e-07, -2.5956e-09, 2.5024e-12, -2.6735e-15, -2.4077e-19, 3.4099e-22),
    3: (0.0, 9.4594e-08, -1.9518e-11, -2.2169e-13, 2.0919e-16, 5.5647e-19, -2.275e-22),
    4: (0.0, 2.9309e-06, -9.5395e-11, 4.1607e-13, 5.7614e-15, -6.4864e-18, 3.8284e-21),
    11: (0.0, -3.5617e-06, -7.2305e-09, 1.5497e-12, 2.4782e-15, -2.3639e-18, 1.2345e-20),
    12: (-0.72657, -3.3117e-06, -1.361e-09, -5.8027e-12, 2.374e-15, 7.7167e-18, 6.3706e-22),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (101.164, 5.5, 1.49378),  # 1
    (37.5879, 26.32587, None),
    (-230.518, 4.5, 1.56932),
    (327.2455, 32.69226, None),
    (INF, 2.0, None),  # 5
    (70.6667, 9.0, 1.80642),
    (-115.0674, 13.77648, None),
    (-116.6265, 2.5, 1.81264),
    (48.5101, 15.0, 1.48915),
    (-68.3708, 7.0, None),  # 10
    (-41.8443, 6.0, 1.49378),
    (-34.5169, 118.1496, None),
    (INF, 3.0, 1.49378),
    (-100.0, 5.00229, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["element_1"] = 1 / focal_length(build(ROWS[0:2], first=1))
out["element_2"] = 1 / focal_length(build(ROWS[2:4], first=3))
out["element_3"] = 1 / focal_length(build(ROWS[5:7], first=6))
out["element_4"] = 1 / focal_length(build(ROWS[7:9], first=8))
out["element_5"] = 1 / focal_length(build(ROWS[8:10], front=1.81264, first=9))
out["element_6"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_7"] = 1 / focal_length(build(ROWS[12:14], first=13))
print(json.dumps(out))
