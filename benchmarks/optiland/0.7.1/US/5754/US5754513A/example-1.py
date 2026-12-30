"""Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 5
EPD = 0.17  # no value depends on it
DISTANCE = 0.55  # of the object

POSITIONS = {  # d2, d4, d5, d7, d8
    1: (23.9, 2.9, 0.0, 1.526, 0.6),
    2: (14.0, 10.99, 2.0, 1.341, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.54772, 0.00050718, 3.256e-05, -6.0919e-06, -1.6366e-06),
    7: (-21.8737, 0.0098897, -0.0029123, 0.00057052, -5.0245e-05),
}  # fmt: skip


def rows(d2, d4, d5, d7, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (INF, 3.0, 1.514546),  # 1
        (INF, d2, None),
        (-156.0, 1.2, 1.87833),
        (-20.58, d4, None),
        (INF, d5, None),  # 5
        (2.0282, 2.6, 1.4981),
        (-5.2236, d7, None),
        (INF, d8, 1.58),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754513A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
