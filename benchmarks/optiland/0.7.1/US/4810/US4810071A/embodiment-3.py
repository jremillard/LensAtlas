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
    1: (1.7, 19.37, 7.490067),
    2: (20.663, 0.4, 7.505039),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.00037927, -1.7027e-06, 9.4522e-08),
}  # fmt: skip


def rows(d3, d5, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (22.6575, 1.4, 1.80518),  # 1
        (14.8305, 4.7, 1.60311),
        (99.5521, d3, None),
        (-41.0757, 1.4, 1.60311),
        (17.2949, d5, None),  # 5
        (7.7609, 2.8, 1.7725),
        (-33.7841, 1.0, None),
        (INF, 1.6444, None),
        (-18.7585, 1.0, 1.80518),
        (7.4105, 0.34, None),  # 10
        (36.4353, 1.7, 1.7725),
        (-8.8037, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810071A/embodiment-3")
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
