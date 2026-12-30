"""Relay lens of a rigid endoscope, 8 lenses, NA 0.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 2.0532e-05, 1.31245e-06, -2.73124e-08),
    9: (0.0, -2.0532e-05, -1.31245e-06, 2.73124e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.449, 33.69, 1.58913),  # 1
    (INF, 2.38, None),
    (19.258, 2.23, 1.51633),
    (-10.902, 0.5, 1.63387),
    (-8.243, 3.03, 1.9027),  # 5
    (-19.416, 2.02, None),
    (INF, 2.02, None),
    (19.416, 3.03, 1.9027),
    (8.243, 0.5, 1.63387),
    (10.902, 2.23, 1.51633),  # 10
    (-19.258, 2.38, None),
    (INF, 33.69, 1.58913),
    (-17.449, 5.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079588B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
