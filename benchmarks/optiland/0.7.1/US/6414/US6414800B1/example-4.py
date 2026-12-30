"""Zoom lens for video cameras, 13 elements, 1 to 7.81 mm, f/2.85 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d27
    1: (0.16, 3.18, 1.02, 1.328413),
    2: (2.42, 0.91, 0.35, 2.007536),
    3: (3.06, 0.28, 0.69, 1.665898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-5.57572, 0.015201, -0.00661741, 0.00822409, -0.0132171),
    25: (-3.03297, 0.0, 0.0194316, -0.00823349, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (6.269, 0.24, 1.84666),  # 1
        (3.967, 1.05, 1.496999),
        (-106.696, 0.03, None),
        (3.797, 0.6, 1.696797),
        (12.202, d5, None),  # 5
        (10.149, 0.14, 1.804),
        (0.995, 0.56, None),
        (-3.724, 0.12, 1.696797),
        (4.36, 0.09, None),
        (1.916, 0.37, 1.84666),  # 10
        (-26.443, 0.11, 1.772499),
        (3.515, d12, None),
        (INF, 0.26, None),
        (2.87, 0.34, 1.583126),
        (22.034, 0.17, None),  # 15
        (4.725, 0.12, 1.84666),
        (3.25, 0.09, None),
        (12.489, 0.26, 1.48749),
        (-4.205, 0.25, None),
        (INF, d20, None),  # 20
        (4.536, 0.38, 1.48749),
        (-2.055, 0.1, 1.84666),
        (-5.112, 0.1, None),
        (-63.454, 0.31, 1.583126),
        (-2.873, 0.71, None),  # 25
        (INF, 0.69, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414800B1/example-4")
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
