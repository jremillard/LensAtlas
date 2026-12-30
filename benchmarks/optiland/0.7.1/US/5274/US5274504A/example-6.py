"""Zoom lens, 4 elements, 36.2 to 101.51 mm, f/4.1 to 8.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d9
    1: (9.77, 17.76, 3.98, 6.42163),
    2: (9.61, 7.81, 4.16, 32.36802),
    3: (8.95, 2.97, 4.27, 67.32141),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.83e-05, -2.41e-07, -3.14e-09, -1.78e-12),
    4: (0.0, 2.05e-05, -1.82e-08, 0.0, 0.0),
    7: (0.0, -3.1e-05, 7.72e-08, -1.73e-09, 4.32e-12),
}  # fmt: skip


def rows(d2, d5, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (23.31, 1.5, 1.84666),  # 1
        (18.89, d2, None),
        (205.4, 3.0, 1.497),
        (-13.5, 1.0, None),
        (INF, d5, None),  # 5
        (-52.87, 3.0, 1.59551),
        (-23.21, d7, None),
        (-14.43, 1.7, 1.7725),
        (45551.8, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5274504A/example-6")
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
