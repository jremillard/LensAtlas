"""Zoom lens, 5 elements, 4.4 to 8.78 mm, f/2.8 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (3.16, 4.24, 0.732247),
    2: (1.38, 5.47, 0.717364),
    3: (0.14, 7.26, 0.610084),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (298.089, -0.0132975, 0.00240059, -0.000112956, 0.0),
    2: (-6.673, 0.00726462, -0.0026728, 0.00115842, -0.000124655),
    6: (-1.68, 0.00359073, -0.000937097, 0.000154936, -3.54681e-05),
    10: (1.84, 0.00669764, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-41.781, 0.6, 1.8061),  # 1
        (3.177, 0.66, None),
        (6.332, 0.62, 1.84666),
        (24.596, d4, None),
        (INF, 0.1, None),  # 5
        (2.662, 0.95, 1.51633),
        (-6.827, 0.1, None),
        (9.099, 0.86, 1.8061),
        (-2.887, 0.61, 1.68893),
        (3.039, d10, None),  # 10
        (INF, 0.5, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-1")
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
