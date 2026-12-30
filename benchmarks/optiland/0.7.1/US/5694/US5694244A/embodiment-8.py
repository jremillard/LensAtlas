"""Zoom viewfinder, angular magnification 0.43 to 1.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 27
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8, d12
    1: (1.9, 1.5, 15.05, 1.6),
    2: (1.5, 7.44, 2.4, 8.71),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.000113, -2.02e-07, 0.0),
    7: (0.0, 0.000612, 5.48e-06, 0.0),
    8: (0.0, -0.000285, 4.43e-06, 0.0),
    12: (0.0, 0.000184, 9.05e-07, 0.0),
    23: (0.0, -3.77e-05, -2.32e-07, 1.55e-09),
}  # fmt: skip


def rows(d2, d6, d8, d12):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (INF, 1.55, 1.49176),  # 1
        (INF, d2, None),
        (31.25, 1.5, 1.58547),
        (12.0, 0.0, None),
        (12.0, 3.5, 1.49176),  # 5
        (-15.685, d6, None),
        (-7.45, 1.4, 1.49176),
        (11.256, d8, None),
        (15.668, 2.3, 1.49176),
        (-9.8, 0.0, None),  # 10
        (-9.8, 1.5, 1.58547),
        (-11.191, d12, None),
        (INF, 0.2, 1.49176),
        (INF, 19.8, None),
        (19.634, 2.0, 1.6668),  # 15
        (INF, 0.8, None),
        (INF, 0.4, 1.51633),
        (INF, 0.0, None),
        (INF, 0.4, 1.51633),
        (INF, 4.4, None),  # 20
        (INF, 34.14, 1.80518),
        (INF, 3.15, None),
        (37.614, 2.6, 1.49176),
        (-22.017, 2.0, None),
        (INF, 1.2, 1.49176),  # 25
        (INF, 12.73, None),
        (INF, 0.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5694244A/embodiment-8")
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
out["fe"] = focal_length(build(table[16:24], first=17))
out["fo_1"] = focal_length(build(table[0:16], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:16], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
