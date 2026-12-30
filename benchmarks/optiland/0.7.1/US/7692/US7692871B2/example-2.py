"""Zoom lens, 13 elements, 5.2 to 102.24 mm, f/2.87 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d21, d25, d27
    1: (0.8, 34.44, 7.73, 5.43, 3.637081),
    2: (31.09, 4.78, 11.11, 15.31, 3.646883),
    3: (39.49, 1.88, 38.63, 2.46, 3.635597),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0440217, -5.94488e-05, -5.65696e-07, 1.25757e-08, -4.84879e-10),
    23: (-0.478176, -5.01954e-06, 8.05793e-07, -3.14984e-08, 4.85734e-10),
}  # fmt: skip


def rows(d5, d13, d21, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (70.756, 1.9, 1.8061),  # 1
        (35.603, 5.88, 1.496999),
        (6219.853, 0.1, None),
        (34.737, 4.35, 1.603112),
        (141.972, d5, None),  # 5
        (50.161, 1.0, 1.882997),
        (8.871, 3.81, None),
        (63.421, 0.85, 1.882997),
        (16.76, 2.91, None),
        (-52.934, 0.75, 1.882997),  # 10
        (64.163, 0.1, None),
        (21.229, 2.3, 1.92286),
        (-443.451, d13, None),
        (INF, 1.39, None),
        (10.252, 3.18, 1.743198),  # 15
        (36.275, 1.82, None),
        (18.242, 1.05, 1.8061),
        (9.667, 0.26, None),
        (14.736, 0.6, 2.0033),
        (6.874, 2.07, 1.693501),  # 20
        (-116.545, d21, None),
        (INF, 0.0, None),
        (23.388, 2.52, 1.743198),
        (-30.811, 0.5, 1.717362),
        (110.106, d25, None),  # 25
        (INF, 0.75, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692871B2/example-2")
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
