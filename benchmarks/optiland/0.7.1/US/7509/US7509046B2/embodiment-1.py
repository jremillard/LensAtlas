"""Relay finder for a single-lens reflex camera, embodiment 1. Optiland 0.7.1.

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

POSITIONS = {  # d24, d29
    1: (7.68, 3.36),
    2: (5.5, 5.54),
    3: (9.84, 1.2),
}

ASPHERES = {  # surface: K, A4
    6: (0.1155, 6.48e-06),
    17: (-0.8404, 1.39e-05),
    18: (84.0521, 1.29e-05),
    20: (-0.6627, 3.05e-05),
}  # fmt: skip


def rows(d24, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (INF, 10.0, 1.51633),  # 1
        (INF, 22.8, 1.51633),
        (INF, 10.8, 1.51633),
        (INF, 8.92, None),
        (INF, 7.88, None),  # 5
        (14.94, 4.72, 1.6935),
        (200.43, 0.44, None),
        (14.06, 4.81, 1.804),
        (25.38, 2.09, None),
        (INF, 0.75, None),  # 10
        (-14.5, 1.1, 1.84666),
        (10.42, 8.92, None),
        (300.05, 1.6, 1.71736),
        (26.5, 5.46, 1.804),
        (-22.88, 10.71, None),  # 15
        (INF, 11.22, None),
        (30.04, 5.55, 1.52542),
        (-276.45, 10.67, None),
        (INF, 11.0, None),
        (56.07, 3.05, 1.52542),  # 20
        (INF, 0.0, None),
        (INF, 4.14, None),
        (INF, 1.0, 1.51633),
        (INF, d24, None),
        (-14.71, 1.37, 1.84666),  # 25
        (66.77, 6.56, 1.60311),
        (-20.0, 0.5, None),
        (244.69, 3.62, 1.7859),
        (-39.79, d29, None),
        (37.55, 3.3, 1.834),  # 30
        (INF, -986.8647, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7509046B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["fA"] = focal_length(build(table[24:31], first=25))
out["diopter_1"] = None  # this program cannot calculate it
out["diopter_2"] = None  # this program cannot calculate it
out["diopter_3"] = None  # this program cannot calculate it
print(json.dumps(out))
