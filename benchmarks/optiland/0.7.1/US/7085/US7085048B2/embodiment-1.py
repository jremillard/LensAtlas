"""Zoom viewfinder, angular magnification 0.39 to 0.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (6.616, 0.0),
    2: (3.524, 2.404),
    3: (1.295, 5.647),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.0026437, -8.3639e-05, -9.7824e-06, 6.7879e-08),
    4: (0.0, -0.00026296, -6.2017e-05, -3.6509e-06, 2.622e-07),
    9: (0.0, -0.00010735, 1.1374e-06, -3.5545e-08, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-13.4984, 0.8, 1.58423),  # 1
        (12.8856, d2, None),
        (19.3414, 3.47, 1.49236),
        (-5.0133, d4, None),
        (INF, 14.375, None),  # 5
        (INF, 0.0, None),
        (9.3858, 31.0, 1.52542),
        (INF, 0.5, None),
        (13.5064, 2.1, 1.49236),
        (-48.4441, 15.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7085048B2/embodiment-1")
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
out["fn"] = focal_length(build(table[0:2], first=1))
out["fp"] = focal_length(build(table[2:4], first=3))
out["fe"] = focal_length(build(table[4:10], first=5))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
