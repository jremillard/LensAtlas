"""Zoom lens, 9 elements, 39.3 to 104.29 mm, f/3.9 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d17
    1: (3.0, 11.92, 7.103958),
    2: (8.21, 5.53, 25.46806),
    3: (16.9, 1.14, 47.8105),
}

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, -1.364e-05, 4.224e-08),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (32.55, 1.5, 1.84666),  # 1
        (23.75, 0.5, None),
        (20.34, 2.5, 1.48749),
        (201.6, d4, None),
        (INF, 2.0, None),  # 5
        (-16.41, 1.2, 1.51633),
        (62.12, 6.4, 1.6398),
        (-25.54, 4.0, None),
        (90.74, 6.0, 1.58313),
        (-10.7, 1.1, 1.84666),  # 10
        (-17.62, d11, None),
        (-34.36, 2.3, 1.84666),
        (-21.02, 0.12, None),
        (-34.8, 1.4, 1.713),
        (217.69, 5.0, None),  # 15
        (-17.02, 1.7, 1.713),
        (-90.19, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831772A/example-8")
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
