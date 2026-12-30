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
DISTANCE = 6.03  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.32464e-05, 5.77541e-07, -1.73224e-09),
    9: (0.0, 3.32464e-05, -5.77541e-07, 1.73224e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.749, 27.45, 1.58913),  # 1
    (INF, 2.78, None),
    (21.527, 3.38, 1.43875),
    (-8.888, 0.8, 1.63387),
    (-8.671, 4.73, 1.80625),  # 5
    (-16.392, 3.69, None),
    (INF, 3.69, None),
    (16.392, 4.73, 1.80625),
    (8.671, 0.8, 1.63387),
    (8.888, 3.38, 1.43875),  # 10
    (-21.527, 2.78, None),
    (INF, 27.45, 1.58913),
    (-17.749, 6.03, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079588B2/example-1")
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
