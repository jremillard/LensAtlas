"""Zoom viewfinder, angular magnification 0.44 to 1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8
    1: (1.5, 1.5, 15.45, 1.6),
    2: (1.65, 4.43, 8.94, 5.04),
    3: (1.5, 6.97, 2.45, 9.12),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001068, -1.85e-07, 0.0),
    5: (0.0, 0.000583, -8.82e-07, 0.0),
    6: (0.0, -5.1e-06, -1.262e-06, 0.0),
    8: (0.0, 0.0002257, 1.144e-06, 0.0),
    19: (0.0, -5.01e-05, -3.05e-07, 1.89e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 1.55, 1.49176),  # 1
        (INF, d2, None),
        (33.227, 2.5, 1.49176),
        (-16.869, d4, None),
        (-8.803, 1.4, 1.58547),  # 5
        (13.496, d6, None),
        (13.873, 2.7, 1.49176),
        (-13.011, d8, None),
        (INF, 0.2, 1.49176),
        (INF, 19.9, None),  # 10
        (17.649, 2.0, 1.6668),
        (INF, 0.8, None),
        (INF, 0.4, 1.51633),
        (INF, 0.0, None),
        (INF, 0.4, 1.51633),  # 15
        (INF, 4.4, None),
        (INF, 34.14, 1.80518),
        (INF, 3.15, None),
        (19.15, 2.6, 1.49176),
        (-46.906, 2.0, None),  # 20
        (INF, 1.2, 1.49176),
        (INF, 13.01, None),
        (INF, 0.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5694244A/embodiment-5")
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
out["fe"] = focal_length(build(table[12:20], first=13))
out["fo_1"] = focal_length(build(table[0:12], first=1))
table = rows(*POSITIONS[3])
out["fo_3"] = focal_length(build(table[0:12], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
