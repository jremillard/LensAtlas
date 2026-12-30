"""Camera lens, 6 elements, 4.51 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.002209, -0.0001012, 1.6778e-05, -7.2348e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.224, 0.8, 1.48749),  # 1
    (5.801, 1.07, None),
    (98.436, 0.8, 1.48749),
    (6.814, 8.5, None),
    (INF, 1.0, None),  # 5
    (-1983.367, 1.54, 1.762),
    (-9.991, 1.63, None),
    (5.507, 3.34, 1.60311),
    (-7.643, 0.8, 1.80518),
    (7.395, 3.15, None),  # 10
    (10.825, 2.05, 1.58913),
    (-9.705, 0.63, None),
    (INF, 0.8, 1.51633),
    (INF, 1.44, 1.54771),
    (INF, 0.8, None),  # 15
    (INF, 0.75, 1.51633),
    (INF, 1.19, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6339508B1/embodiment-8")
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
