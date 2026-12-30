"""Relay finder for a single-lens reflex camera, embodiment 2. Optiland 0.7.1.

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
    1: (7.66, 3.31),
    2: (5.48, 5.49),
    3: (9.81, 1.16),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-0.8405, 1.73e-05, 0.0),
    18: (84.0517, 1.64e-05, 0.0),
    20: (-0.6627, 4.5e-05, -1.81e-07),
}  # fmt: skip


def rows(d24, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (INF, 10.0, 1.51633),  # 1
        (INF, 22.8, 1.51633),
        (INF, 10.8, 1.51633),
        (INF, 8.92, None),
        (INF, 7.88, None),  # 5
        (14.32, 4.64, 1.713),
        (484.25, 0.41, None),
        (15.5, 4.78, 1.804),
        (23.2, 2.07, None),
        (INF, 0.75, None),  # 10
        (-15.23, 1.33, 1.84666),
        (10.3, 8.86, None),
        (312.27, 1.49, 1.71736),
        (27.57, 5.55, 1.804),
        (-22.16, 10.71, None),  # 15
        (INF, 11.24, None),
        (31.04, 5.53, 1.52542),
        (-291.42, 10.67, None),
        (INF, 11.0, None),
        (52.58, 3.05, 1.49236),  # 20
        (INF, 0.0, None),
        (INF, 4.14, None),
        (INF, 1.0, 1.51633),
        (INF, d24, None),
        (-14.33, 1.34, 1.84666),  # 25
        (75.22, 6.54, 1.60311),
        (-20.34, 0.5, None),
        (238.56, 3.8, 1.7859),
        (-37.8, d29, None),
        (40.09, 3.23, 1.834),  # 30
        (-797.23, -947.7228, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7509046B2/embodiment-2")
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
