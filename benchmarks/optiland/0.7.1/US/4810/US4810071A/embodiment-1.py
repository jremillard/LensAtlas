"""Zoom lens, 6 elements, 10 to 25 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d5, d12
    1: (1.7, 22.507, 7.128911),
    2: (23.81, 0.4, 7.120057),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.0017215, -1.606e-05, 3.8639e-07),
}  # fmt: skip


def rows(d3, d5, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (30.2711, 1.4, 1.80518),  # 1
        (19.4182, 4.6, 1.60311),
        (381.9549, d3, None),
        (-66.6923, 1.4, 1.6516),
        (19.8213, d5, None),  # 5
        (5.9984, 2.9, 1.7725),
        (25.3722, 1.0, None),
        (INF, 1.9702, None),
        (-10.7502, 1.0, 1.80518),
        (7.1338, 0.3131, None),  # 10
        (8.0711, 1.8, 1.7725),
        (-11.7568, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810071A/embodiment-1")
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
