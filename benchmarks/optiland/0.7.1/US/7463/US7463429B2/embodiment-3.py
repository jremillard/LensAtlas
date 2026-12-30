"""Zoom lens, 8 elements, 2.67 to 5.76 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.13  # no value depends on it

POSITIONS = {  # d6, d7, d17, d19
    1: (23.32, 5.68, 2.0, 2.825342),
    2: (9.69, 3.84, 3.84, 2.822537),
    3: (4.37, 2.0, 5.68, 2.819862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.77216, -5.64997e-06, 2.47083e-10, 3.34484e-19, 1.80763e-27),
}  # fmt: skip


def rows(d6, d7, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (19.78209, 0.9, 1.64),  # 1
        (8.26867, 5.4, None),
        (-30.2248, 0.9, 1.64),
        (10.33476, 1.4, None),
        (12.85371, 2.2, 1.84666),  # 5
        (24.84249, d6, None),
        (INF, d7, None),
        (38.83714, 1.7, 1.7859),
        (-21.0782, 0.1, None),
        (9.03651, 2.5, 1.6968),  # 10
        (19.64571, 1.26, None),
        (-17.6397, 1.8, 1.80518),
        (8.85416, 1.2, None),
        (60.0, 2.2, 1.6968),
        (-12.5, 0.8, None),  # 15
        (13.75, 4.2, 1.5168),
        (-11.2, d17, None),
        (INF, 2.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7463429B2/embodiment-3")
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
