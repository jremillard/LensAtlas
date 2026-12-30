"""Projection lens of a rangefinder, 2 elements, 10.15 mm, f/1.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.9  # um
STOP = 1  # not given in the patent
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.532, -0.00019713, -2.1883e-06, -7.8732e-08),
    6: (-0.0672, 0.001601, -7.711e-06, 2.297e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.183, 1.9, 1.48536),  # 1
    (-100.0, 0.2, None),
    (INF, 9.0, 1.48536),
    (INF, 0.2, None),
    (100.0, 2.34, 1.48536),  # 5
    (-5.665, 5.623089, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341186A/lens-table-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
