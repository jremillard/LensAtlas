"""Projection lens for a rear projection monitor, 183.3 mm F/6, example 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 678.082  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.6491e-07, -5.1379e-12, 2.891e-15, 1.4003e-19, -4.7468e-23, 3.3993e-26),
    2: (-0.039547, 4.8188e-08, -1.2494e-10, -5.4518e-15, -7.4403e-18, -2.0186e-21, -1.9195e-25),
    3: (0.0, 3.5359e-08, 3.3287e-11, 1.2428e-14, -5.5119e-20, -9.8146e-22, 1.6775e-26),
    4: (0.0, 7.6687e-07, 2.036e-10, 1.8715e-14, 2.0883e-17, -3.1454e-21, 5.6244e-24),
    12: (0.0, -1.578e-06, -2.5812e-10, -2.0488e-15, 6.9872e-18, 5.4533e-21, -2.7725e-24),
    13: (-0.72657, -1.2188e-06, -1.2723e-10, 4.7287e-15, 1.3535e-17, 1.8001e-21, -4.8033e-25),
    15: (-1.0, 7.5603e-08, -5.0818e-12, 1.4379e-16, -1.4663e-21, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (183.7637, 6.5, 1.49378),  # 1
    (62.2847, 30.73961, None),
    (-231.6253, 6.5, 1.59495),
    (-577.604, 57.80329, None),
    (INF, 0.0, None),  # 5
    (INF, 0.31575, None),
    (148.0523, 9.0, 1.70557),
    (-119.6523, 30.7613, None),
    (-165.7589, 4.0, 1.81264),
    (115.581, 17.0, 1.52033),  # 10
    (-126.9626, 37.16498, None),
    (-96.4014, 7.0, 1.49378),
    (-89.5491, 196.2903, None),
    (INF, 2.0, 1.49378),
    (-125.0, 15.0, None),  # 15
    (INF, 1.8, 1.51872),
    (INF, 0.04128, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-12")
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
out["element_3"] = 1 / focal_length(build(ROWS[6:8], first=7))
out["element_4"] = 1 / focal_length(build(ROWS[8:10], first=9))
out["element_5"] = 1 / focal_length(build(ROWS[9:11], front=1.81264, first=10))
out["element_6"] = 1 / focal_length(build(ROWS[11:13], first=12))
out["element_7"] = 1 / focal_length(build(ROWS[13:15], first=14))
print(json.dumps(out))
