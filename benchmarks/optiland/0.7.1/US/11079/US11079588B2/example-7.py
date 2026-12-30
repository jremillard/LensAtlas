"""Relay lens of a rigid endoscope, 7 lenses, NA 0.1. Optiland 0.7.1.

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
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -5.29386e-05, 2.57264e-07, 4.07438e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.911, 17.27, 1.58913),  # 1
    (INF, 13.3, None),
    (20.798, 7.26, 1.43875),
    (-9.808, 0.8, 1.63387),
    (-8.934, 4.9, 1.80625),  # 5
    (-18.011, 1.73, None),
    (INF, 1.73, None),
    (18.011, 4.9, 1.80625),
    (9.808, 7.26, 1.43875),
    (-20.798, 13.3, None),  # 10
    (INF, 17.27, 1.58913),
    (-20.911, 4.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079588B2/example-7")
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
