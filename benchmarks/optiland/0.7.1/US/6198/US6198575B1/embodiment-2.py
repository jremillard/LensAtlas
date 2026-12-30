"""Telescope with image stabilizing, 8 elements, about 7.9×. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.8e-07, 6e-11, 0.0),
    10: (0.0, -4.49e-06, -6.07e-08, -1.05e-08),
    13: (-1.0, -4.6e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (107.873, 3.5, 1.5258),  # 1
    (-184.595, 40.36, None),
    (19.149, 6.0, 1.51633),
    (-69.05, 3.55, 1.62004),
    (17.7, 11.07, None),  # 5
    (INF, 34.0, 1.56883),
    (INF, 2.0, None),
    (INF, 32.0, 1.56883),
    (INF, 5.54, None),
    (8.643, 4.0, 1.58547),  # 10
    (7.471, 12.25, None),
    (23.936, 6.77, 1.49176),
    (-10.075, 0.7, None),
    (-11.19, 2.0, 1.58547),
    (25.294, 0.2, None),  # 15
    (24.157, 6.2, 1.49176),
    (-15.26, 0.5, None),
    (22.703, 3.5, 1.60311),
    (-75.123, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6198575B1/embodiment-2")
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
out["f_objective"] = focal_length(build(ROWS[0:5], first=1))
out["vergence"] = None  # this program cannot calculate it
print(json.dumps(out))
