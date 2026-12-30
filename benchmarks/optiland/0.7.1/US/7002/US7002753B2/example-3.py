"""Projection lens for a rear projection monitor, 129.2 mm F/6, example 3. Optiland 0.7.1.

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
DISTANCE = 587.669  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.0215e-07, -1.3626e-10, 2.4969e-14, 1.4778e-18, -1.3152e-21, 1.7208e-25),
    2: (-0.039547, 1.4344e-07, -4.1991e-10, 1.4743e-13, -7.6239e-17, -3.7373e-21, 1.9241e-24),
    3: (0.0, -1.9343e-08, -9.5155e-12, -2.2939e-14, 4.7688e-18, 6.3601e-21, -1.1006e-24),
    4: (0.0, 1.0102e-06, 1.6231e-11, 4.6262e-14, 1.5936e-16, -1.0202e-19, 3.6344e-23),
    11: (0.0, -1.2542e-06, -8.4103e-10, 1.0797e-13, 5.3568e-17, -3.8487e-20, 9.342e-23),
    12: (-0.72657, -9.1304e-07, -1.7016e-10, -2.888e-13, 9.6122e-17, 1.083e-19, 3.4091e-24),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (160.5875, 7.5, 1.49378),  # 1
    (56.2822, 34.44677, None),
    (-226.7605, 6.0, 1.56932),
    (-83512.02, 48.83702, None),
    (INF, 3.08303, None),  # 5
    (108.6483, 12.0, 1.83932),
    (-155.9742, 20.41136, None),
    (-231.8046, 3.2, 1.81264),
    (69.6695, 20.0, 1.48915),
    (-186.6792, 11.5, None),  # 10
    (-68.8958, 8.5, 1.49378),
    (-53.5439, 166.8575, None),
    (INF, 5.0, 1.49378),
    (-130.0, 10.00062, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-3")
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
out["element_1"] = 1 / focal_length(build(ROWS[2:4], first=3))
out["element_2"] = 1 / focal_length(build(ROWS[5:7], first=6))
out["element_3"] = 1 / focal_length(build(ROWS[7:9], first=8))
out["element_4"] = 1 / focal_length(build(ROWS[8:10], front=1.81264, first=9))
out["element_5"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_6"] = 1 / focal_length(build(ROWS[12:14], first=13))
print(json.dumps(out))
