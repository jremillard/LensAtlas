"""Infrared dot projector lens f/2.27, 3.37 mm, embodiment 5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.80657, 0.097927, 0.11778, -0.22499, 0.15963, 0.0),
    9: (-1.0344, 0.46246, 0.47638, -0.78147, -2.6611, 0.0),
    10: (2.3492, 0.23136, -0.92273, 5.96, -36.641, 0.0),
    11: (6.0667, 0.92604, -0.40008, 13.094, -45.088, 35.79),
    12: (0.87916, 0.48035, -0.37909, 5.5325, -11.663, 7.3283),
    13: (0.00055992, 0.053849, 0.062744, 0.11271, 0.015834, 1.2636),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.019, None),  # 1
    (INF, 0.325, 1.451),
    (INF, 0.019, None),
    (INF, 0.413, 1.508),
    (INF, 0.1, None),  # 5
    (1.875, 0.75, 1.966),
    (4.849, 0.063, None),
    (0.836, 0.405, 1.634),
    (0.566, 0.738, None),
    (-1.932, 0.263, 1.634),  # 10
    (-2.288, 0.283, None),
    (-1.659, 0.625, 1.535),
    (-0.876, 0.25, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10175493B1/embodiment-5")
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
