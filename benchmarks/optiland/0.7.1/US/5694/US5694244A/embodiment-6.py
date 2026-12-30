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

POSITIONS = {  # d2, d6, d8, d10
    1: (1.86, 1.5, 15.07, 1.5),
    2: (1.5, 7.57, 2.64, 8.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.000111, -2.63e-07, 0.0),
    7: (0.0, 0.000697, 4.286e-06, 0.0),
    8: (0.0, -0.000222, 1.862e-06, 0.0),
    10: (0.0, 0.000228, 1.12e-06, 0.0),
    21: (0.0, -3.62e-05, -2.85e-07, 1.77e-09),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 1.55, 1.49176),  # 1
        (INF, d2, None),
        (29.773, 1.5, 1.58547),
        (11.0, 0.0, None),
        (11.0, 3.54, 1.49176),  # 5
        (-15.844, d6, None),
        (-7.387, 1.4, 1.49176),
        (11.313, d8, None),
        (17.073, 2.38, 1.49176),
        (-10.765, d10, None),  # 10
        (INF, 0.2, 1.49176),
        (INF, 19.8, None),
        (20.065, 2.0, 1.6668),
        (INF, 0.8, None),
        (INF, 0.4, 1.51633),  # 15
        (INF, 0.0, None),
        (INF, 0.4, 1.51633),
        (INF, 4.4, None),
        (INF, 34.14, 1.80518),
        (INF, 3.15, None),  # 20
        (40.539, 2.6, 1.49176),
        (-21.196, 2.0, None),
        (INF, 1.2, 1.49176),
        (INF, 14.28, None),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5694244A/embodiment-6")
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
out["fe"] = focal_length(build(table[14:22], first=15))
out["fo_1"] = focal_length(build(table[0:14], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:14], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
