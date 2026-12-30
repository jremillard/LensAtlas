"""Viewfinder with an eyepiece that tilts, relay lens, 0.5 times. Optiland 0.7.1.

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
    1: (0.0, -0.00035448, -2.0522e-07, 2.5029e-07),
    8: (0.0, -7.2723e-06, -1.0732e-06, 4.0039e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.4016, 2.0, 1.49241),  # 1
    (-8.8134, 9.5036, None),
    (10.2843, 4.3108, 1.49241),
    (-78.9221, 49.3125, None),
    (38.7422, 2.0, 1.7859),  # 5
    (-10.7392, 1.4053, 1.84666),
    (-35.6242, 0.9979, None),
    (59.4039, 2.9994, 1.49241),
    (79.8355, 60.3531, None),
    (-43.6899, 2.999, 1.49241),  # 10
    (-14.2844, 10.7257, None),
    (16.8927, 5.5407, 1.49241),
    (101.2573, 21.5828, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5557458A/embodiment-4")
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
out["front"] = focal_length(build(ROWS[4:9], first=5))
print(json.dumps(out))
