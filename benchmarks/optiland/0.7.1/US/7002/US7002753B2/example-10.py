"""Projection lens for a rear projection monitor, 169.1 mm F/8, example 10. Optiland 0.7.1.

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
DISTANCE = 641.827  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.3619e-07, -9.8974e-12, 1.2031e-14, 1.4595e-18, 1.8561e-22, -4.0125e-26),
    2: (-0.039547, -1.5725e-07, -2.6487e-10, 1.5765e-14, -2.011e-17, -8.039e-21, 1.1174e-24),
    3: (0.0, -1.8009e-07, 3.5484e-12, 2.5341e-14, 2.6061e-17, 6.2369e-21, -5.5936e-24),
    4: (0.0, 8.3573e-07, 1.6782e-10, 9.3073e-14, 8.2129e-17, -2.0601e-20, 2.0068e-23),
    11: (0.0, -1.2181e-06, -5.7741e-10, -6.6345e-14, -1.9375e-17, -1.1559e-20, -8.4347e-24),
    12: (-0.72657, -5.5249e-07, -4.6154e-11, -2.774e-14, 3.9365e-17, 1.3688e-20, -5.0708e-24),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (258.2072, 6.0, 1.49378),  # 1
    (59.3331, 22.32865, None),
    (-283.4921, 6.0, 1.59495),
    (-274.7015, 56.12022, None),
    (INF, 1.0, None),  # 5
    (104.705, 7.0, 1.70557),
    (-122.1513, 19.4194, None),
    (-658.7906, 3.968, 1.81264),
    (80.1333, 12.0, 1.48915),
    (-293.1384, 30.12323, None),  # 10
    (-64.0961, 6.0, 1.49378),
    (-83.1455, 164.0162, None),
    (INF, 6.2, 1.49378),
    (-135.0, 14.98035, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-10")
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
