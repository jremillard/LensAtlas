"""Relay lens of a rigid endoscope, 8 lenses, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.7893  # of the object

ASPHERES = {  # surface: K, A4
    4: (0.5062, -0.0033438),
    10: (0.5062, 0.0033438),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.335, 4.799, 2.01169),  # 1
    (-3.8708, 2.1366, 1.62409),
    (4.092, 1.5293, None),
    (3.9257, 5.0818, 1.43985),
    (-2.618, 0.5884, 1.65425),  # 5
    (-4.8779, 0.7316, None),
    (INF, 0.7316, None),
    (4.8779, 0.5884, 1.65425),
    (2.618, 5.0818, 1.43985),
    (-3.9257, 1.5293, None),  # 10
    (-4.092, 2.1366, 1.62409),
    (3.8708, 4.799, 2.01169),
    (-15.335, 1.7893, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10859811B2/example-7")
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
out["TL"] = None  # this program cannot calculate it
print(json.dumps(out))
