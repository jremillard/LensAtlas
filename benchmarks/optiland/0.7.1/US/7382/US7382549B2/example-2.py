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
    1: (0.8, 29.6, 10.2, 3.4),
    2: (13.6, 8.9, 11.1, 9.4),
    3: (23.2, 1.5, 28.1, 6.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.519, -9.82e-05, -4.32e-07, 1.54e-08, -3.64e-10),
    16: (0.0, -0.000623, -2.49e-06, -5.58e-07, -1.52e-08),
    17: (0.0, -0.000663, 3.78e-06, -8.83e-07, 4.5e-09),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (24.41, 1.0, 1.90366),  # 1
        (16.58, 4.6, 1.58313),
        (-195.75, d3, None),
        (-75.95, 0.9, 1.883),
        (15.49, 2.7, None),  # 5
        (-17.31, 0.9, 1.883),
        (20.77, 0.7, None),
        (24.96, 2.4, 1.92286),
        (-39.4, d9, None),
        (INF, 0.8, None),  # 10
        (15.77, 2.4, 1.6935),
        (-28.03, 0.3, None),
        (6.46, 2.8, 1.497),
        (19.27, 0.8, 1.78472),
        (5.47, d15, None),  # 15
        (40.61, 1.9, 1.6935),
        (-29.25, d17, None),
        (INF, 0.9, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.6, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7382549B2/example-2")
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
