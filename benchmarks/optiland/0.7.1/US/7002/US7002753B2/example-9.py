"""Projection lens for a rear projection monitor, 170.9 mm F/8, example 9. Optiland 0.7.1.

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
DISTANCE = 641.551  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.2482e-07, -2.1613e-11, 1.0591e-14, 1.5679e-18, 2.0005e-22, -7.8114e-26),
    2: (-0.039547, 9.9987e-08, -2.4123e-10, 3.6729e-14, -1.3731e-17, -6.1726e-21, 2.0133e-24),
    3: (0.0, -1.5056e-07, -1.1192e-11, 2.4849e-14, 2.1932e-17, 5.1684e-21, -4.1736e-24),
    4: (0.0, 9.0123e-07, 1.163e-10, 6.6039e-14, 8.1894e-17, -1.6775e-20, 1.3048e-23),
    11: (0.0, -1.3235e-06, -4.3404e-10, -5.7712e-14, -4.4624e-17, -1.2254e-20, 1.1853e-23),
    12: (-0.72657, -5.7464e-07, -1.4213e-11, -2.8368e-15, 4.8037e-17, -1.2352e-20, -4.1708e-24),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (195.3287, 6.0, 1.49378),  # 1
    (66.1364, 24.84996, None),
    (-214.3693, 6.0, 1.59495),
    (-496.9632, 54.15163, None),
    (INF, 1.0, None),  # 5
    (108.4953, 7.0, 1.72056),
    (-129.5536, 28.89147, None),
    (-514.9892, 3.0, 1.81264),
    (95.0696, 10.0, 1.48915),
    (-393.3115, 21.80206, None),  # 10
    (-67.1037, 6.0, 1.49378),
    (-76.9841, 165.2632, None),
    (INF, 6.2, 1.49378),
    (-130.0, 15.00088, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-9")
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
