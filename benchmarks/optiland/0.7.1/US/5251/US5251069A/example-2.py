"""Small lens for an image sensor, 2 elements, 5.99 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it
DISTANCE = 307.332  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.87101, 0.00625802, -3.80279e-05, 0.0, 0.0),
    2: (-1.31636, -0.0258346, 0.00474393, 0.0, 0.0),
    3: (-1.49829, -0.0559767, 0.0106388, -0.00144178, 7.92364e-05),
    4: (-7.37499, 0.00481425, -0.00500481, 0.000940866, -6.45239e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.124, 6.0, 1.49399),  # 1
    (12.581, 0.5, None),
    (2.366, 1.0, 1.49399),
    (2.031, 1.0525, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-2")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
