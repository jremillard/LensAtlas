"""Zoom lens, 10 elements, 1 to 16 mm, f/1.65 to 2.93. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d15, d20
    1: (0.22, 5.78, 2.46, 1.885391),
    2: (4.04, 1.96, 1.37, 2.978401),
    3: (5.12, 0.88, 2.68, 1.686255),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-2.428, 0.003873, 0.0002253, -2.804e-05, -2.798e-06),
    18: (6.725, 0.005997, 0.0008073, -0.0007072, 0.0003799),
}  # fmt: skip


def rows(d5, d11, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (11.172, 0.31, 1.84666),  # 1
        (5.738, 1.2, 1.603112),
        (-70.776, 0.05, None),
        (5.01, 0.73, 1.712995),
        (12.4, d5, None),  # 5
        (9.837, 0.14, 1.772499),
        (1.206, 0.61, None),
        (-2.849, 0.14, 1.696797),
        (3.164, 0.18, None),
        (2.963, 0.36, 1.84666),  # 10
        (123.034, d11, None),
        (INF, 0.26, None),
        (4.976, 0.17, 1.834),
        (3.84, 1.07, 1.583126),
        (-9.115, d15, None),  # 15
        (3.596, 0.17, 1.84666),
        (1.899, 0.99, 1.603112),
        (-5.573, 0.71, None),
        (INF, 1.03, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5712733A/example-9")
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
