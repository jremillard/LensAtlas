"""Camera lens, 6 elements, 4.67 mm, f/2.8. Optiland 0.7.1.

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
    7: (0.0, 0.00021899, -7.1464e-06, 1.0891e-06, 0.0),
    12: (0.0, 0.0015933, -5.7616e-05, 7.7259e-06, -3.8745e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.551, 0.8, 1.48749),  # 1
    (6.14, 1.32, None),
    (147.959, 0.8, 1.48749),
    (7.145, 8.2, None),
    (INF, 1.0, None),  # 5
    (32.774, 2.16, 1.6935),
    (-10.067, 2.63, None),
    (5.104, 2.95, 1.60311),
    (-31.004, 0.8, 1.80518),
    (4.151, 1.56, None),  # 10
    (11.35, 2.89, 1.58913),
    (-6.422, 1.25, None),
    (INF, 0.83, 1.51633),
    (INF, 1.33, 1.54771),
    (INF, 0.5, None),  # 15
    (INF, 0.62, 1.51633),
    (INF, 1.03, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6339508B1/embodiment-10")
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
