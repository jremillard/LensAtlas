"""Zoom lens, 11 elements, 1 to 12.48 mm, f/1.85 to 2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 4.55, 1.84, 0.950996),
    2: (3.37, 1.09, 0.74, 2.295998),
    3: (4.74, 0.25, 1.4, 1.100427),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (9.06137e-09, -0.00227319, 0.000607584, 7.25925e-05, 1.64596e-06),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (15.449, 0.26, 1.84666),  # 1
        (6.129, 0.25, None),
        (8.956, 0.83, 1.6968),
        (-71.603, 0.04, None),
        (4.802, 0.91, 1.6968),  # 5
        (43.875, d6, None),
        (11.125, 0.17, 1.7725),
        (1.414, 0.62, None),
        (-3.537, 0.15, 1.72),
        (2.0, 0.22, None),  # 10
        (2.472, 0.52, 1.84666),
        (17.515, d12, None),
        (INF, 0.33, None),
        (6.4, 0.76, 1.58313),
        (-3.231, 0.11, None),  # 15
        (-2.231, 0.22, 1.60342),
        (-2.984, d17, None),
        (3.942, 0.17, 1.84666),
        (1.97, 0.74, 1.51633),
        (-6.18, 0.22, None),  # 20
        (66.671, 0.41, 1.48749),
        (-6.079, 1.09, None),
        (INF, 1.09, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754346A/example-2")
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
