"""Zoom lens, 5 elements, 5.93 to 11.35 mm, f/2.88 to 4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (10.05, 2.25, 5.32, 0.425144),
    2: (5.26, 4.18, 5.69, 0.435489),
    3: (1.87, 4.62, 7.55, 0.443852),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.09577, 0.00270515, -7.40449e-05, 2.20971e-06, -4.78643e-08),
    6: (-0.29931, -0.000408483, 4.81758e-05, -1.81425e-05, 7.96952e-07),
    9: (0.0, 0.00398465, 0.00115012, -0.00025351, 5.47141e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (85.653, 1.2, 1.85),  # 1
        (3.885, 1.45, None),
        (8.129, 1.5, 2.0033),
        (40.496, d4, None),
        (INF, 0.7, None),  # 5
        (3.289, 2.3, 1.48749),
        (-13.772, 0.2, None),
        (14.24, 0.9, 1.8331),
        (4.634, d9, None),
        (145.438, 1.3, 1.48749),  # 10
        (-17.455, d11, None),
        (INF, 1.5, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7139132B2/embodiment-5")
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
