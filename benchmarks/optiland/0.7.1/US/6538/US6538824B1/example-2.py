"""Zoom lens, 7 elements, 4.505 to 12.8915 mm, f/2.5359 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d19
    1: (13.05471, 3.13949, 1.2192),
    2: (4.91856, 8.57782, 1.2192),
    3: (2.0, 14.14762, 1.2192),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00071162, 1.4779e-05, -6.237e-08, 2.8762e-08),
    12: (0.0, 0.0041399, 0.00014041, 4.6776e-05, -6.7224e-07),
}  # fmt: skip


def rows(d6, d12, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (124.1886, 0.5, 1.8061),  # 1
        (6.4891, 0.2, None),
        (8.8097, 0.5, 1.6935),
        (5.1613, 1.5167, None),
        (7.8189, 1.9968, 1.84666),  # 5
        (22.4795, d6, None),
        (INF, 1.0, None),
        (5.749, 3.2514, 1.834),
        (-28.3433, 0.5, 1.84666),
        (4.4271, 0.0037, None),  # 10
        (3.8345, 2.186, 1.6935),
        (9.6822, d12, None),
        (28.5044, 1.687, 1.8061),
        (-18.4888, 0.5, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6538824B1/example-2")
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
