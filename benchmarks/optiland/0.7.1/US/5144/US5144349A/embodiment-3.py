"""Viewfinder, 7 elements, angular magnification 0.44 to 1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (15.928, 2.018, 12.221),
    2: (6.986, 6.32, 16.861),
    3: (1.229, 1.855, 27.083),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00015328, 1.0667e-05, -2.2246e-07),
    3: (0.0, -0.00041896, 6.0583e-06, -1.6789e-07),
    7: (0.0, 2.0847e-05, -7.7204e-06, 2.2006e-07),
    13: (0.0, -5.1692e-05, 5.3472e-07, -8.6017e-09),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-50.4139, 1.56, 1.58362),  # 1
        (18.0604, d2, None),
        (8.469, 4.022, 1.4923),
        (-17.1715, 0.3873, None),
        (21.1772, 1.0, 1.58362),  # 5
        (8.2486, d6, None),
        (12.8699, 1.6024, 1.4923),
        (28.2815, d8, None),
        (11.9246, 3.0, 1.4923),
        (INF, 2.5, None),  # 10
        (INF, 33.7221, 1.4923),
        (INF, 2.1, None),
        (16.581, 2.8, 1.4923),
        (-48.918, 16.3, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144349A/embodiment-3")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
