"""Relay lens of a rigid endoscope, 8 lenses, NA 0.14. Optiland 0.7.1.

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
DISTANCE = 5.33  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.54882e-05, 4.06157e-07, 2.27961e-09),
    9: (0.0, 3.54882e-05, -4.06157e-07, -2.27961e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.247, 27.82, 1.58913),  # 1
    (INF, 3.23, None),
    (21.047, 3.3, 1.43875),
    (-9.083, 0.8, 1.6206),
    (-8.632, 4.46, 1.80625),  # 5
    (-16.312, 3.91, None),
    (INF, 3.91, None),
    (16.312, 4.46, 1.80625),
    (8.632, 0.8, 1.6206),
    (9.083, 3.3, 1.43875),  # 10
    (-21.047, 3.23, None),
    (INF, 27.82, 1.58913),
    (-18.247, 5.33, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079588B2/example-8")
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
