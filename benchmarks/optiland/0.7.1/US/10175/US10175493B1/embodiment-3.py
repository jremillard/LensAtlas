"""Infrared dot projector lens f/2.67, 3.18 mm, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.16  # no value depends on it
DISTANCE = 450.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.71997, 0.047212, -0.034382, -0.011875, -0.21859, 0.0),
    11: (-1.2333, 0.74741, 0.48696, 2.6394, -10.899, 0.0),
    12: (-1.51, -0.57898, 4.2559, 10.39, -179.34, 0.0),
    13: (-0.82492, 0.97433, 4.4853, 14.216, -77.275, 0.0),
    14: (1.8381, 1.1363, 2.2262, -4.0842, 2.828, 0.0),
    15: (-0.37006, -0.025393, -0.012615, 1.0175, -4.0036, 8.866),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.015, None),  # 1
    (INF, 0.15, 1.451),
    (INF, 0.015, None),
    (INF, 0.15, 1.508),
    (INF, 0.05, None),  # 5
    (INF, 0.4, 1.525),
    (INF, 0.05, None),
    (1.179, 0.58, 1.669),
    (2.78, 0.108, None),
    (0.974, 0.551, 1.618),  # 10
    (0.621, 0.591, None),
    (-0.681, 0.241, 1.641),
    (-0.743, 0.161, None),
    (-1.179, 0.58, 1.535),
    (-0.8, 0.19, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10175493B1/embodiment-3")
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
