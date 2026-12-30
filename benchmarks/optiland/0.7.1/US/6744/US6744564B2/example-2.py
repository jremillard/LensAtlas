"""Zoom lens, 9 elements, 1 to 3 mm, f/2.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (3.03, 0.38, 0.83, -0.01401878),
    2: (1.17, 1.38, 0.78, -0.02161877),
    3: (0.27, 3.35, 0.32, -0.02481162),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0386501, -0.00371941, 0.008721, 4.6118e-05),
    8: (0.0, -0.0663342, -0.0550821, -0.0432431, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (17.447, 0.19, 1.7859),  # 1
        (1.843, 0.11, None),
        (3.105, 0.24, 1.7432),
        (1.33, 0.28, None),
        (1.814, 0.51, 1.80518),  # 5
        (5.663, d6, None),
        (INF, 0.15, None),
        (0.918, 0.4, 1.8061),
        (5.48, 0.15, 1.84666),
        (0.826, 0.22, None),  # 10
        (4.528, 0.21, 1.6935),
        (-2.567, d12, None),
        (4.061, 0.35, 1.48749),
        (-4.932, d14, None),
        (INF, 0.27, 1.54771),  # 15
        (INF, 0.15, None),
        (INF, 0.15, 1.51633),
        (INF, 0.19, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744564B2/example-2")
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
