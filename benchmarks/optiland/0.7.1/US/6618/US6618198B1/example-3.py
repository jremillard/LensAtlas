"""Zoom lens for reflex cameras, 10 elements, 29.65 to 74.83 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20, d21
    1: (37.09, 2.34, 18.45, 0.0, 44.13435),
    2: (11.08, 10.72, 10.07, 8.37, 44.12773),
    3: (0.91, 19.09, 1.7, 16.75, 44.12721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 5.259191e-06, -8.361761e-09, 1.1271e-10, -3.658179e-13),
}  # fmt: skip


def rows(d6, d12, d16, d20, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (59.321, 1.8, 1.7725),  # 1
        (23.928, 6.9, None),
        (-281.686, 1.6, 1.7725),
        (46.196, 0.1, None),
        (33.427, 3.9, 1.80518),  # 5
        (83.983, d6, None),
        (58.116, 1.45, 1.84666),
        (26.317, 0.12, None),
        (27.522, 4.0, 1.6968),
        (-134.358, 0.1, None),  # 10
        (36.762, 3.15, 1.6968),
        (-228.351, d12, None),
        (INF, 1.75, None),
        (-47.294, 2.1, 1.85026),
        (-23.767, 1.3, 1.60311),  # 15
        (50.584, d16, None),
        (168.851, 1.0, 1.71736),
        (29.281, 0.4, None),
        (32.347, 6.0, 1.60311),
        (-39.707, d20, None),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618198B1/example-3")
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
