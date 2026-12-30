"""Optical pickup lens, 1 element, 2.928 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 0.15  # no value depends on it
DISTANCE = 15.145  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.08016, -0.00640957, -0.00223361, 0.000410737, -0.000350889),
    2: (-0.908246, 0.0116397, -0.00498123, 5.01327e-05, 4.83135e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.54, 2.43, 1.51922),  # 1
    (-2.54979, 1.848, None),
    (INF, 1.2, 1.55),
    (INF, 0.0, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014271A/example-1")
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
out["mag"] = magnification(lens)
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
