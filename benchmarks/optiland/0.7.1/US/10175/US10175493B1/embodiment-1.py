"""Infrared dot projector lens f/2.87, 3.49 mm, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.17  # no value depends on it
DISTANCE = 750.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.028342, -0.010088, -0.007968, 0.0099676, 0.0),
    7: (-11.217, -0.019506, 0.011006, -0.050397, 0.0),
    8: (-0.10935, 0.009846, -0.054974, -0.12344, 0.0),
    9: (0.34977, -0.002985, -0.05889, -0.061677, 0.0),
    10: (-0.17596, -0.048239, 0.091873, 0.071319, 0.89878),
    11: (-2.3361, -0.0070939, -1.0771, -4.9712, 0.0),
    12: (0.4414, -0.61346, 3.8544, -42.897, 0.0),
    13: (-1.2875, 1.9097, 4.5155, 3.2107, -57.945),
    14: (-8.0823, 0.99959, 3.7737, -12.239, 5.306),
    15: (0.25066, 0.19403, -0.0048913, 0.2109, 1.1654),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.015, None),  # 1
    (INF, 0.26, 1.451),
    (INF, 0.02, None),
    (INF, 0.34, 1.616),
    (INF, 0.08, None),  # 5
    (1.206, 0.45, 1.641),
    (5.143, 0.055, None),
    (2.563, 0.3, 1.641),
    (0.877, 0.05, None),
    (0.729, 0.75, 1.535),  # 10
    (1.032, 0.392, None),
    (-0.655, 0.341, 1.618),
    (-0.761, 0.083, None),
    (-0.929, 0.73, 1.618),
    (-0.847, 0.199, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10175493B1/embodiment-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
