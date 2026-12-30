"""Zoom lens, 12 elements, 21.5 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d22
    1: (22.504, 37.670704),
    2: (0.5, 51.021198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.226e-06, -3.539e-09, 2.546e-12, -3.371e-17),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (84.839, 2.4, 1.79668),  # 1
        (22.425, 4.8, None),
        (89.55, 2.0, 1.79668),
        (29.42, 4.0, None),
        (72.95, 2.0, 1.79668),  # 5
        (42.56, 6.0, None),
        (43.6, 3.8, 1.72825),
        (-3230.0, d8, None),
        (61.32, 1.8, 1.62374),
        (-80.084, 3.0, None),  # 10
        (31.73, 4.5, 1.6223),
        (-22.088, 1.0, 1.79668),
        (40.721, 0.1, None),
        (24.05, 3.0, 1.54739),
        (14.01, 6.5, 1.54814),  # 15
        (-55.266, 2.0, None),
        (-41.17, 1.5, 1.80518),
        (24.62, 2.0, None),
        (-330.2, 3.8, 1.50137),
        (-20.9, 0.4, None),  # 20
        (-1262.13, 2.1, 1.5168),
        (-33.667, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4364641A/embodiment-1")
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
print(json.dumps(out))
