"""Zoom lens, 4 elements, 3.219 to 8.487 mm, f/2.8 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.16  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (5.83321, 0.65023, 0.502912),
    2: (3.29698, 2.25107, 0.504151),
    3: (1.52569, 5.19828, 0.50677),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.0044963, 0.0011928, -6.1456e-05),
    2: (0.0, -0.0059954, 0.0018182, 5.4713e-06),
    4: (-1.992, 0.0068196, -0.00046381, 0.0),
    5: (0.0, 0.011181, -0.001202, 8.4288e-05),
    7: (3.1471, -0.013938, 0.0046177, -0.0015879),
    9: (-0.7915, 0.006563, -0.001163, 7.055e-05),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-7.898, 0.67, 1.52542),  # 1
        (6.245, d2, None),
        (INF, 0.75, None),
        (2.581, 1.4, 1.52542),
        (-3.679, 1.02, None),  # 5
        (-8.795, 0.99, 1.60687),
        (3.222, d7, None),
        (19.576, 0.88, 1.52542),
        (-7.913, 1.4, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7411729B2/example-2")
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
