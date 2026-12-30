"""Zoom viewfinder, angular magnification 0.42 to 1.31. Optiland 0.7.1.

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

POSITIONS = {  # d4, d6, d10
    1: (1.5, 16.06, 1.5),
    2: (8.05, 2.43, 8.58),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 5.42e-05, 2.6e-08, 0.0),
    5: (0.0, 0.000698, -4.02e-06, 0.0),
    7: (0.0, 5.63e-05, 7.5e-06, 0.0),
    10: (0.0, 0.00017, 6.66e-06, 0.0),
    21: (0.0, -5.86e-05, 2.24e-08, -1.1e-10),
}  # fmt: skip


def rows(d4, d6, d10):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 1.55, 1.49176),  # 1
        (INF, 1.49, None),
        (24.028, 2.8, 1.49176),
        (-27.284, d4, None),
        (-8.76, 1.4, 1.49176),  # 5
        (10.886, d6, None),
        (13.488, 3.0, 1.49176),
        (-7.0, 0.0, None),
        (-7.0, 1.5, 1.58547),
        (-11.917, d10, None),  # 10
        (INF, 0.2, 1.49176),
        (INF, 19.8, None),
        (17.988, 2.0, 1.6668),
        (INF, 0.8, None),
        (INF, 0.4, 1.51633),  # 15
        (INF, 0.0, None),
        (INF, 0.4, 1.51633),
        (INF, 4.4, None),
        (INF, 34.14, 1.80518),
        (INF, 3.15, None),  # 20
        (1587.349, 2.6, 1.49176),
        (-14.533, 2.0, None),
        (INF, 1.2, 1.49176),
        (INF, 12.0, None),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5694244A/embodiment-3")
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
