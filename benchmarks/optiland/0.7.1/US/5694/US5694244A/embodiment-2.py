"""Zoom viewfinder, angular magnification 0.43 to 1.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10
    1: (1.5, 14.68, 1.5),
    2: (6.78, 2.48, 8.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.0001366, -3.31e-07, 0.0),
    7: (0.0, 0.000955, 6.83e-06, 0.0),
    8: (0.0, -0.000135, 1.7e-06, 0.0),
    10: (0.0, 0.000246, 7.2e-07, 0.0),
    21: (0.0, -3.22e-05, -5.46e-07, 4.65e-09),
}  # fmt: skip


def rows(d6, d8, d10):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 1.55, 1.49176),  # 1
        (INF, 1.49, None),
        (27.0, 1.5, 1.58547),
        (10.5, 0.0, None),
        (10.5, 3.8, 1.49176),  # 5
        (-14.77, d6, None),
        (-6.608, 1.4, 1.49176),
        (11.662, d8, None),
        (18.454, 2.38, 1.49176),
        (-10.109, d10, None),  # 10
        (INF, 0.2, 1.49176),
        (INF, 19.8, None),
        (19.138, 2.0, 1.6668),
        (INF, 0.8, None),
        (INF, 0.4, 1.51633),  # 15
        (INF, 0.0, None),
        (INF, 0.4, 1.51633),
        (INF, 4.4, None),
        (INF, 34.14, 1.80518),
        (INF, 3.15, None),  # 20
        (39.167, 2.6, 1.49176),
        (-21.558, 2.0, None),
        (INF, 1.2, 1.49176),
        (INF, 13.59, None),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5694244A/embodiment-2")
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
out["fe"] = focal_length(build(table[10:14], first=11))
out["fo_1"] = focal_length(build(table[0:14], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:14], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
