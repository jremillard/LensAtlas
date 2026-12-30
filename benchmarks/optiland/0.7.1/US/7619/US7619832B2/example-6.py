"""Zoom lens, 6 elements, 6.4 to 10.36 mm, f/3.55 to 4.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d14, d16
    1: (8.44, 5.0, 2.626899),
    2: (3.01, 6.47, 2.631658),
    3: (1.0, 7.36, 2.625522),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.00521824, 1.85904e-05, 0.000448315, -0.000156662, 2.29432e-05),
    10: (4.61553, 0.00188617, 1.71106e-05, 2.50225e-05, 5.38693e-06),
}  # fmt: skip


def rows(d7, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (12.271, 1.0, 1.6968),  # 1
        (8.122, 3.19, None),
        (INF, 12.0, 1.7725),
        (INF, 0.61, None),
        (-14.128, 1.5, 1.84666),  # 5
        (-12.108, 0.7, 1.48749),
        (84.072, d7, None),
        (INF, 0.3, None),
        (4.679, 2.2, 1.7432),
        (-17.498, 0.3, None),  # 10
        (-10.357, 1.0, 1.69895),
        (4.46, 0.2, None),
        (8.349, 2.0, 1.6968),
        (-16.887, d14, None),
        (INF, 1.25, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619832B2/example-6")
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
