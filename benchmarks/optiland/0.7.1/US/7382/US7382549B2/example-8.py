"""Zoom lens, 9 elements, 6.5 to 62.6 mm, f/2.8 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.9, 27.0, 8.0, 3.8),
    2: (17.0, 9.1, 10.3, 7.3),
    3: (26.3, 1.5, 27.2, 3.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.519, -8.55e-05, -6.39e-06, 4.07e-07, -2.94e-09),
    12: (0.0, 2.03e-05, -6.27e-06, 4.08e-07, -2.32e-09),
    16: (0.0, 6.58e-05, -2.74e-05, 1.36e-06, -3.53e-08),
    17: (0.0, 6.45e-05, -2.94e-05, 1.35e-06, -3.35e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (25.93, 1.0, 1.90366),  # 1
        (17.69, 5.7, 1.58313),
        (-312.64, d3, None),
        (-235.08, 0.9, 1.883),
        (9.25, 3.0, None),  # 5
        (-21.51, 0.9, 1.883),
        (94.67, 0.5, None),
        (25.18, 2.0, 1.92286),
        (-61.09, d9, None),
        (INF, 0.8, None),  # 10
        (16.74, 2.3, 1.6935),
        (-27.26, 0.2, None),
        (5.85, 3.1, 1.497),
        (15.3, 0.8, 1.78472),
        (4.7, d15, None),  # 15
        (13.75, 1.8, 1.6935),
        (127.03, d17, None),
        (INF, 0.9, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.6, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7382549B2/example-8")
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
