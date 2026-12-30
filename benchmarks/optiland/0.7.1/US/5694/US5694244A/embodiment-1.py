"""Zoom viewfinder, angular magnification 0.44 to 1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (1.52, 14.98, 1.5),
    2: (6.95, 2.39, 8.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001483, -3.49e-07, 0.0),
    5: (0.0, 0.000477, 2.14e-06, 0.0),
    6: (0.0, -0.0002167, 3.2e-06, 0.0),
    8: (0.0, 0.0002525, 8.42e-07, 0.0),
    17: (0.0, -3.46e-05, -9.98e-07, 1.107e-08),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 1.55, 1.49176),  # 1
        (INF, 1.49, None),
        (43.3, 2.5, 1.49176),
        (-14.39, d4, None),
        (-8.5, 1.4, 1.58547),  # 5
        (13.11, d6, None),
        (13.9, 2.7, 1.49176),
        (-12.611, d8, None),
        (INF, 0.2, 1.49176),
        (INF, 19.94, None),  # 10
        (20.049, 2.0, 1.6668),
        (-379.03, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 4.4, None),
        (INF, 34.14, 1.80518),  # 15
        (INF, 3.15, None),
        (18.113, 2.6, 1.49176),
        (-54.3, 2.0, None),
        (INF, 1.2, 1.49176),
        (INF, 12.0, None),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5694244A/embodiment-1")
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
out["fe"] = focal_length(build(table[12:18], first=13))
out["fo_1"] = focal_length(build(table[0:12], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
