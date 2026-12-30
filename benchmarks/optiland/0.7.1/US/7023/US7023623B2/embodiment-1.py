"""Zoom lens, 7 elements, 5.817 to 17.423 mm, f/2.8 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (14.832, 4.051, 2.89, 1.135546),
    2: (6.799, 10.6, 1.75, 1.119135),
    3: (1.097, 18.856, 1.82, 1.098017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.817589, 3.43794e-05, 3.12408e-07, -1.38434e-08, 3.13288e-10),
    6: (-0.103669, -0.000180096, -9.49587e-06, 1.06823e-06, -5.88664e-08),
    13: (0.0, -8.69685e-05, 7.80173e-06, -2.22915e-07, 1.51594e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (225.905, 1.5, 1.75016),  # 1
        (5.766, 2.663, None),
        (11.648, 1.63, 1.84666),
        (30.495, d4, None),
        (INF, 0.9, None),  # 5
        (7.161, 1.68, 1.80431),
        (126.608, 0.489, None),
        (11.95, 1.87, 1.7433),
        (-27.949, 0.7, 1.84666),
        (5.026, 0.629, None),  # 10
        (84.504, 1.2, 1.834),
        (-20.572, d12, None),
        (16.576, 1.9, 1.66556),
        (-67.979, d14, None),
        (INF, 2.3, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7023623B2/embodiment-1")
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
