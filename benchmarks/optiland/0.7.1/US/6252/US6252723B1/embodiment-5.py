"""Endoscope objective with zoom, 6 elements, 1.07 to 1.7 mm, f/7.2 to 11.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.054  # no value depends on it

POSITIONS = {  # d6, d9, d20
    1: (0.2, 1.30746, -0.0323),
    2: (1.20746, 0.3, 0.0883),
}

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, -0.086636, -0.034303),
}  # fmt: skip


def rows(d6, d9, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (0.5012, 0.6125, None),
        (INF, 0.9539, 1.618),
        (-1.1459, 0.05, None),
        (2.6528, 0.5, 1.51633),  # 5
        (-2.7819, d6, None),
        (INF, 0.1, None),
        (-2.4333, 0.3, 1.883),
        (1.6593, d9, None),
        (1.2526, 0.7, 1.883),  # 10
        (-2.1707, 0.1757, None),
        (-1.6001, 0.2995, 1.84666),
        (3.576, 0.2, None),
        (INF, 0.62, 1.514),
        (INF, 0.03, None),  # 15
        (INF, 0.4, 1.52287),
        (INF, 1.1229, None),
        (INF, 1.2, 1.51633),
        (INF, 0.5, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-5")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
