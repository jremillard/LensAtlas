"""Zoom lens, 8 elements, 4.4 to 11.01 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d17
    1: (6.98, 0.7, 2.75, 0.8, 2.888193),
    2: (2.64, 1.62, 1.83, 3.47, 2.874235),
    3: (0.8, 2.7, 0.75, 6.07, 2.843133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000741955, 3.25222e-05, 9.26293e-07, 5.54121e-08),
    15: (0.0, 0.00252516, 0.000190859, -4.95038e-05, 5.47322e-06),
}  # fmt: skip


def rows(d6, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (20.343, 1.0, 1.659275),  # 1
        (4.693, 1.35, None),
        (7.82, 1.0, 1.697),
        (4.386, 1.02, None),
        (8.193, 1.35, 1.847),  # 5
        (9.56, d6, None),
        (17.115, 1.5, 1.494952),
        (-8.881, 0.2, None),
        (4.859, 1.51, 1.487),
        (70.517, 0.7, None),  # 10
        (INF, d11, None),
        (-13.721, 1.0, 1.847),
        (21.968, d13, None),
        (7.132, 1.26, 1.578153),
        (168.746, d15, None),  # 15
        (INF, 3.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191896B1/example-2")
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
