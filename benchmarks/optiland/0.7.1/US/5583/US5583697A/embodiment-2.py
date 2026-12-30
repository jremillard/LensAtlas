"""Zoom lens, 11 elements, 1 to 12.08 mm, f/1.85 to 2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d23
    1: (0.18, 4.17, 1.6, 0.5046135),
    2: (2.64, 1.71, 0.63, 1.47691),
    3: (4.08, 0.26, 1.22, 0.9048778),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.1933, -0.034852, -0.015989, 0.032545, -0.026019),
}  # fmt: skip


def rows(d5, d11, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (9.6519, 0.263, 1.84666),  # 1
        (5.1379, 1.1732, 1.60311),
        (-37.5887, 0.0405, None),
        (4.2987, 0.5866, 1.6968),
        (10.4626, d5, None),  # 5
        (6.6585, 0.1214, 1.883),
        (1.2109, 0.536, None),
        (-2.3065, 0.1214, 1.713),
        (2.3065, 0.2023, None),
        (2.7604, 0.3439, 1.84666),  # 10
        (-36.5613, d11, None),
        (INF, 0.22, None),
        (3.8882, 0.6068, 1.6968),
        (-5.6727, 0.0303, None),
        (1.9474, 0.5562, 1.60311),  # 15
        (11.1719, 0.3918, None),
        (-5.133, 0.1416, 1.84666),
        (2.326, d18, None),
        (3.4236, 0.5866, 1.58313),
        (-2.0328, 0.1214, 1.84666),  # 20
        (-2.4824, 0.6068, None),
        (INF, 1.0113, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583697A/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
