"""Magnifying endoscope objective, 10 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d15, d18
    1: (9.7431, 0.1022, 1.1709, 0.4612, 0.6132),
    2: (2.7253, 0.9801, 0.293, 0.4612, 0.6132),
    3: (1.4649, 0.9801, 0.293, 0.0706, 1.0038),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.0017, -0.039683, 0.18236, -0.064698),
    12: (0.0001, -0.034127, 0.11702, -0.10082),
}  # fmt: skip


def rows(d8, d10, d15, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.2725, 1.883),  # 1
        (0.6916, 0.981, None),
        (4.3863, 0.2385, 1.83481),
        (0.8598, 0.6541, 1.48749),
        (-1.8, 0.6675, None),  # 5
        (5.2687, 0.4429, 1.48749),
        (-1.3362, 0.1703, None),
        (INF, d8, None),
        (INF, 0.2044, 1.883),
        (2.0063, d10, None),  # 10
        (1.3925, 0.6813, 1.43425),
        (26.1064, 0.0681, None),
        (1.6512, 0.8108, 1.6398),
        (-0.8347, 0.2385, 1.883),
        (2.3662, d15, None),  # 15
        (1.3748, 0.8926, 1.56907),
        (-1.4637, 0.2385, 1.84666),
        (INF, d18, None),
        (INF, 1.9077, 1.5592),
        (INF, 0.0341, None),  # 20
        (INF, 0.2044, 1.51633),
        (INF, 0.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764437B2/example-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
