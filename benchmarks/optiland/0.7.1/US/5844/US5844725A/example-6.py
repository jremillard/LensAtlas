"""Zoom lens, 8 elements, 29.01 to 77.73 mm, f/5.7 to 9.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (12.38, 6.443177),
    2: (4.5, 34.480118),
    3: (2.29, 55.531262),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.0001446, 1.431e-06),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (56.22, 1.5, 1.58144),  # 1
        (-240.32, 1.49, None),
        (-16.8, 1.53, 1.7432),
        (34.4, 2.12, None),
        (109.54, 2.89, 1.48749),  # 5
        (-16.87, 0.6, None),
        (35.91, 0.9, 1.84666),
        (24.86, 3.46, 1.48749),
        (-12.3, 0.7, None),
        (INF, d10, None),  # 10
        (-49.74, 3.71, 1.60342),
        (-14.47, 1.94, None),
        (-13.11, 1.2, 1.7725),
        (-44.17, 2.59, None),
        (-16.41, 1.3, 1.7725),  # 15
        (-76.97, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844725A/example-6")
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
