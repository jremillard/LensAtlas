"""Camera lens, 6 elements, 4.53 mm, f/2.8. Optiland 0.7.1.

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
    12: (0.0, 0.0020496, -8.3731e-05, 1.3273e-05, -5.1232e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.243, 0.8, 1.48749),  # 1
    (5.737, 1.53, None),
    (80.379, 0.8, 1.48749),
    (7.142, 9.2, None),
    (INF, 1.0, None),  # 5
    (-76.066, 1.5, 1.801),
    (-9.737, 1.6, None),
    (5.35, 3.32, 1.60311),
    (-6.961, 0.8, 1.80518),
    (7.255, 3.48, None),  # 10
    (11.0, 2.07, 1.58913),
    (-10.135, 0.48, None),
    (INF, 0.8, 1.51633),
    (INF, 1.61, 1.54771),
    (INF, 0.8, None),  # 15
    (INF, 0.75, 1.51633),
    (INF, 1.19, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6339508B1/embodiment-9")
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
