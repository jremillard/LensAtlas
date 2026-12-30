"""Zoom viewfinder, angular magnification 0.43 to 1.33. Optiland 0.7.1.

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

POSITIONS = {  # d6, d8, d12
    1: (1.5, 14.56, 1.5),
    2: (6.65, 2.4, 8.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.0001502, -2.964e-07, 0.0),
    7: (0.0, 0.0007773, 8.603e-06, 0.0),
    8: (0.0, -0.00036, 6.73e-06, 0.0),
    12: (0.0, 0.0002023, 7.32e-07, 0.0),
    23: (0.0, -3.428e-05, -2.87e-07, 2.373e-09),
}  # fmt: skip


def rows(d6, d8, d12):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (INF, 1.55, 1.49176),  # 1
        (INF, 1.49, None),
        (28.628, 1.5, 1.58547),
        (12.0, 0.0, None),
        (12.0, 3.5, 1.49176),  # 5
        (-14.219, d6, None),
        (-6.766, 1.4, 1.49176),
        (10.612, d8, None),
        (15.451, 2.3, 1.49176),
        (-9.8, 0.0, None),  # 10
        (-9.8, 1.5, 1.58547),
        (-10.95, d12, None),
        (INF, 0.2, 1.49176),
        (INF, 19.8, None),
        (20.997, 2.0, 1.6668),  # 15
        (INF, 0.8, None),
        (INF, 0.4, 1.51633),
        (INF, 0.0, None),
        (INF, 0.4, 1.51633),
        (INF, 4.4, None),  # 20
        (INF, 34.14, 1.80518),
        (INF, 3.15, None),
        (39.976, 2.6, 1.49176),
        (-21.342, 2.0, None),
        (INF, 1.2, 1.49176),  # 25
        (INF, 15.65, None),
        (INF, 0.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5694244A/embodiment-4")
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
