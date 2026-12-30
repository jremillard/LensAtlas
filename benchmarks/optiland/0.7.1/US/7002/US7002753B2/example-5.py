"""Projection lens for a rear projection monitor, 83.41 mm F/4.75, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 706.58  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.6914e-06, -8.1946e-10, 3.6405e-13, 2.7667e-17, -1.0762e-19, 3.5704e-23),
    2: (-0.039547, 2.5396e-07, -1.3857e-09, 2.0227e-12, -2.6768e-15, -2.5275e-19, 2.4112e-22),
    3: (0.0, -5.6233e-08, -3.6837e-10, -3.5247e-13, 3.4946e-16, 7.9557e-19, -4.1882e-22),
    4: (0.0, 2.1606e-06, -5.8182e-10, -6.1924e-13, 5.9161e-15, -7.0468e-18, 3.9078e-21),
    8: (0.0, -3.5183e-06, -5.172e-09, 4.2001e-12, 1.8739e-14, 2.6471e-17, 7.4945e-21),
    9: (-0.72657, -2.6671e-06, -1.3137e-09, -2.6658e-12, -1.7201e-15, 4.6175e-17, 2.1987e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (121.3135, 5.5, 1.49378),  # 1
    (37.3704, 26.87716, None),
    (-104.8318, 4.5, 1.59495),
    (-566.5882, 22.1692, None),
    (82.6919, 8.0, 1.71615),  # 5
    (-172.1754, 8.27182, None),
    (INF, 25.30855, None),
    (-53.8297, 6.0, 1.49378),
    (-31.3113, 1.11, None),
    (-6014.279, 12.0, 1.48915),  # 10
    (-48.209, 2.5, 1.81264),
    (-200.0814, 115.78167, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-5")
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
out["element_3"] = 1 / focal_length(build(ROWS[4:6], first=5))
out["element_4"] = 1 / focal_length(build(ROWS[7:9], first=8))
out["element_5"] = 1 / focal_length(build(ROWS[9:11], first=10))
out["element_6"] = 1 / focal_length(build(ROWS[10:12], front=1.48915, first=11))
print(json.dumps(out))
