"""Zoom lens, 7 elements, 1 to 2 mm, f/2.49 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (2.12, 0.79, 0.59, 0.299815),
    2: (0.84, 1.45, 0.57, 0.299718),
    3: (0.41, 2.35, 0.32, 0.291898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.114032, 0.0267387, -0.323821, 0.420448, -0.339683),
    6: (0.0, -0.0307051, 0.0268063, 0.0, 0.0, 0.0),
    13: (0.0, -0.0275565, 0.156521, -0.560681, 1.06327, -0.773626),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (15.872, 0.21, 1.6747),  # 1
        (0.984, 0.51, None),
        (2.011, 0.25, 1.84666),
        (3.882, d4, None),
        (INF, 0.0, None),  # 5
        (1.049, 0.38, 1.6935),
        (-18.496, 0.06, None),
        (-1.875, 0.14, 1.522494),
        (1.019, 0.1, None),
        (7.075, 0.08, 1.805181),  # 10
        (0.879, 0.35, 1.772499),
        (-1.696, d12, None),
        (2.412, 0.25, 1.58313),
        (-39.003, d14, None),
        (INF, 0.43, 1.54427),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7113347B2/example-3")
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
