"""Relay lens of a rigid endoscope, 8 lenses, NA 0.125. Optiland 0.7.1.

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
DISTANCE = 1.5203  # of the object

ASPHERES = {  # surface: K, A4
    4: (0.7292, -0.0040535),
    10: (0.7292, 0.0040535),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.0823, 2.971, 1.88815),  # 1
    (-3.2361, 1.48, 1.61669),
    (1.9643, 0.8708, None),
    (3.752, 3.705, 1.49846),
    (-2.0323, 0.6446, 1.61669),  # 5
    (-3.4301, 0.0941, None),
    (INF, 0.0941, None),
    (3.4301, 0.6446, 1.61669),
    (2.0323, 3.705, 1.49846),
    (-3.752, 0.8708, None),  # 10
    (-1.9643, 1.48, 1.61669),
    (3.2361, 2.971, 1.88815),
    (-5.0823, 1.5203, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10859811B2/example-9")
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
