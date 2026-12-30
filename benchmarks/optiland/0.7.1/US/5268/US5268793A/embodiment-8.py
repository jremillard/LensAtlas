"""Zoom lens, 10 elements, 52.2 to 5.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (23.464, 1.5, 8.7, 1.5, 4.747872),
    2: (18.595, 6.369, 3.069, 7.131, 4.749198),
    3: (1.0, 23.963, 6.026, 4.174, 4.747424),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, 0.0004485, 8.7324e-06, -6.6098e-07, 3.3684e-08, -6.0241e-10),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (47.447, 1.3, 1.8335),  # 1
        (28.472, 5.1, 1.6968),
        (3410.292, 0.1, None),
        (24.782, 3.0, 1.6968),
        (45.006, d5, None),  # 5
        (44.568, 0.9, 1.7725),
        (6.385, 3.0, None),
        (-51.731, 0.9, 1.7725),
        (32.401, 1.0, None),
        (10.734, 2.0, 1.8335),  # 10
        (15.76, d11, None),
        (INF, d12, None),
        (11.676, 3.8, 1.60311),
        (48.155, 0.1, None),
        (11.233, 3.2, 1.7725),  # 15
        (28.935, 1.0, None),
        (-2789.789, 0.9, 1.80518),
        (8.788, 1.0, None),
        (8.695, 3.0, 1.713),
        (3328.895, d20, None),  # 20
        (INF, 3.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268793A/embodiment-8")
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
