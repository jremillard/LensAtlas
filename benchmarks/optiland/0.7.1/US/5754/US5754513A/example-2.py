"""Disc reading optics, 2 lenses, NA 0.36, for a substrate of 1.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 5
EPD = 0.26  # no value depends on it
DISTANCE = 0.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.54772, 0.00050718, 3.256e-05, -6.0919e-06, -1.6366e-06),
    7: (-21.8737, 0.0098897, -0.0029123, 0.00057052, -5.0245e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.514546),  # 1
    (INF, 15.4, None),
    (20.58, 1.2, 1.87833),
    (156.0, 9.6, None),
    (INF, 2.0, None),  # 5
    (2.0282, 2.6, 1.4981),
    (-5.2236, 1.328, None),
    (INF, 1.2, 1.58),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754513A/example-2")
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
