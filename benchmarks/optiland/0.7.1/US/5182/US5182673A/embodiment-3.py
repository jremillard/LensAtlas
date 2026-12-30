"""Zoom lens, 10 elements, 36.496 to 101.979 mm, f/2.87 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (28.852, 7.128255),
    2: (11.826, 16.83309),
    3: (0.938, 34.17516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.179177, -3.612813e-06, 3.874821e-09, 2.971765e-10, 1.76706e-12),
    18: (-0.718998, -1.85024e-06, -3.234995e-08, 3.320808e-10, -6.586454e-13),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-69.698, 0.8, 1.883),  # 1
        (37.077, 0.928, None),
        (39.268, 3.589, 1.84666),
        (467.492, d4, None),
        (21.197, 6.6, 1.63854),  # 5
        (-31.186, 0.8, 1.834),
        (-177.85, 1.478, None),
        (INF, 1.685, None),
        (18.309, 3.731, 1.497),
        (-75.042, 1.184, None),  # 10
        (-40.565, 0.888, 1.8503),
        (14.872, 0.1, None),
        (14.646, 10.0, 1.59551),
        (-12.062, 1.435, 1.816),
        (-23.162, 11.152, None),  # 15
        (-12.511, 6.131, 1.755),
        (76.754, 3.756, 1.84666),
        (-85.092, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-3")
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
