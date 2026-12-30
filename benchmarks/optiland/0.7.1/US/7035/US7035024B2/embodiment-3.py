"""Camera lens, 3 elements, 3.75 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, 0.10215, -0.12757, 0.13558, -0.043424),
    5: (-1.598452, -0.011105, -0.005636, 0.017281, -0.001576),
    6: (-1.462717, -0.044799, 0.003302, 0.000607, -0.000176),
    7: (-1.139131, -0.040271, 1.4818e-05, 0.000568, -7.0572e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (1.934, 1.0, 1.48749),
    (-38.0, 0.49, None),
    (-1.038, 0.94, 1.50914),
    (-1.465, 0.1, None),  # 5
    (1.92, 1.16, 1.50914),
    (2.108, 0.5, None),
    (INF, 0.45, 1.51633),
    (INF, 0.2, None),
    (INF, 0.3, 1.51633),  # 10
    (INF, 0.4977795, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035024B2/embodiment-3")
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
