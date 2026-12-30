"""Zoom lens, 12 elements, 1 to 9.5 mm, f/1.85 to 2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d21, d23
    1: (0.13, 3.22, 1.15, 0.82, 0.8994698),
    2: (1.92, 1.44, 0.52, 1.45, 0.8904535),
    3: (3.11, 0.25, 1.15, 0.82, 0.9017091),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.007767, 0.001563, 0.001829),
}  # fmt: skip


def rows(d5, d10, d15, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (4.505, 0.163, 1.80518),  # 1
        (2.968, 1.09, 1.51633),
        (-17.857, 0.032, None),
        (3.015, 0.327, 1.60311),
        (4.581, d5, None),  # 5
        (3.442, 0.098, 1.883),
        (1.017, 0.588, None),
        (-1.275, 0.082, 1.48749),
        (1.641, 0.295, 1.84666),
        (10.618, d10, None),  # 10
        (INF, 0.245, None),
        (2.384, 0.623, 1.58313),
        (-2.649, 0.07, None),
        (-2.017, 0.114, 1.74077),
        (-4.414, d15, None),  # 15
        (2.967, 0.131, 1.84666),
        (1.879, 0.067, None),
        (3.015, 0.426, 1.48749),
        (-3.015, 0.024, None),
        (2.786, 0.278, 1.48749),  # 20
        (10.084, d21, None),
        (INF, 0.819, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5221994A/example-3")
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
