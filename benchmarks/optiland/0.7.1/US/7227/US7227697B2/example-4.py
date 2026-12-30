"""Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (4.67, 0.32, 0.8, 0.55509),
    2: (2.29, 0.44, 3.07, 0.428552),
    3: (0.22, 0.92, 4.66, 0.437143),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00569641, 0.000235992, -2.52963e-05),
    2: (0.0, 0.00209681, 0.000885379, 4.65698e-05),
    4: (-1.264, -0.00299871, 0.000856382, -0.00245981),
    5: (0.0, 0.0232834, -0.00913667, 9.53145e-05),
    7: (-0.733, 0.00038736, 0.0227818, -0.00556995),
    9: (-2.574, -0.00523761, -0.000527217, 3.23103e-05),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-6.033, 0.5, 1.52542),  # 1
        (6.342, d2, None),
        (INF, -0.02, None),
        (2.148, 1.43, 1.52542),
        (-2.989, d5, None),  # 5
        (6.27, 0.5, 1.84666),
        (1.851, d7, None),
        (-8.613, 1.13, 1.52542),
        (-3.368, 2.52, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227697B2/example-4")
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
