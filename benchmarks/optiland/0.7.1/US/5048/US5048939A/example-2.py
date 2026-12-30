"""Zoom lens, 11 elements, 9.7 to 53.4 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d12, d23
    1: (0.71, 13.99, 5.62, 4.364785),
    2: (13.9, 1.6, 4.82, 4.370936),
    3: (16.58, 2.74, 1.0, 4.37153),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.159, -0.0001276, 6.312e-07, -1.817e-08, 1.147e-10),
}  # fmt: skip


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (51.03, 0.9, 1.8467),  # 1
        (27.47, 4.78, 1.5891),
        (-91.0, 0.2, None),
        (21.96, 2.77, 1.5891),
        (49.92, d5, None),  # 5
        (20.98, 0.85, 1.7432),
        (9.007, 2.78, None),
        (-13.96, 0.85, 1.7432),
        (10.34, 2.32, 1.8467),
        (305.8, d10, None),  # 10
        (-16.04, 0.85, 1.7215),
        (-75.46, d12, None),
        (13.79, 3.03, 1.5891),
        (-79.06, 0.8, None),
        (INF, 1.8, None),  # 15
        (13.47, 3.68, 1.5891),
        (-34.56, 0.2, None),
        (11.67, 0.85, 1.8467),
        (6.53, 1.0, None),
        (11.54, 2.5, 1.5407),  # 20
        (28.46, 8.0, None),
        (INF, 5.5, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048939A/example-2")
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
