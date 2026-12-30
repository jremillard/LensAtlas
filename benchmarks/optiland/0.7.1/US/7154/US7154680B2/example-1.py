"""Zoom lens, 11 elements, 6.3 to 30 mm, f/3.45 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d22
    1: (0.8, 12.16, 6.29, 0.8, 7.91),
    2: (9.79, 3.17, 4.81, 2.28, 7.91),
    3: (12.48, 0.5, 0.6, 2.29, 12.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.931, 5.9171e-05, 2.90815e-06, -1.08556e-07, 2.24559e-09),
    17: (-29.246, -0.000570286, -1.28534e-05, 2.15879e-07, 2.23253e-10),
}  # fmt: skip


def rows(d6, d11, d14, d19, d22):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (54.57, 0.9, 1.84666),  # 1
        (11.0, 1.81, None),
        (INF, 10.0, 1.72916),
        (INF, 0.1, None),
        (30.91, 1.72, 1.72916),  # 5
        (-14.405, d6, None),
        (-26.16, 0.8, 1.788),
        (14.011, 0.63, None),
        (457.967, 0.8, 1.788),
        (6.65, 1.24, 1.84666),  # 10
        (16.769, d11, None),
        (INF, 0.2, None),
        (12.661, 1.05, 1.60342),
        (167.903, d14, None),
        (7.883, 2.1, 1.497),  # 15
        (418.441, 0.1, None),
        (24.648, 2.37, 1.48749),
        (-6.463, 0.8, 1.80518),
        (-8.662, d19, None),
        (-66.837, 0.8, 1.801),  # 20
        (5.161, 1.43, 1.497),
        (13.36, d22, None),
        (INF, 1.53, 1.68893),
        (INF, 1.0, None),
        (INF, 0.69, 1.51633),  # 25
        (INF, 0.92, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7154680B2/example-1")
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
