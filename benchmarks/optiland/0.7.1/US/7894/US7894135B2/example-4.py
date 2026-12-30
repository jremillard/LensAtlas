"""Zoom lens, 13 elements, 6.6 to 64.6 mm, f/3.61 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d24, d26
    1: (0.7, 20.08, 1.5, 6.73, 5.62, 1.511157),
    2: (14.46, 3.81, 4.0, 4.97, 7.38, 1.520847),
    3: (19.3, 1.48, 1.5, 9.69, 2.66, 1.519171),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-154.303, -0.000255352, 2.38816e-05, -6.81134e-07),
    21: (-1.64957, 8.28444e-05, 3.31601e-06, -1.15059e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (32.924, 1.3, 1.805181),  # 1
        (21.055, 4.0, 1.496999),
        (-248.176, 0.1, None),
        (20.377, 2.4, 1.603112),
        (56.51, d5, None),  # 5
        (43.312, 0.7, 1.882997),
        (5.928, 2.91, None),
        (-30.329, 0.6, 1.696797),
        (19.619, 0.4, None),
        (10.895, 1.7, 1.92286),  # 10
        (27.754, d11, None),
        (INF, 1.5, None),
        (10.298, 2.0, 1.6935),
        (-33.4, 2.99, None),
        (61.357, 0.6, 1.84666),  # 15
        (8.105, 0.18, None),
        (11.585, 2.1, 1.603112),
        (-13.897, d18, None),
        (-22.957, 1.0, 1.496999),
        (8.619, 0.1, 1.51421),  # 20
        (9.116, d21, None),
        (13.128, 2.9, 1.804),
        (-18.78, 0.6, 1.92286),
        (-51.178, d24, None),
        (INF, 1.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7894135B2/example-4")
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
