"""Camera lens, 4 elements, 1 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.437886, -0.05096744, -3.672974, 129.0241, -532.8737),
    2: (1.712599, 2.265553, 25.43207, 340.0884, 670.3048),
    4: (-12.679, -6.86553, 30.71079, -65.85477, 911.5346),
    5: (-0.128008, 0.2298116, 31.09354, -311.7176, 1225.756),
    6: (-10.30079, 3.021589, -21.06266, 62.82047, -66.14596),
    7: (-0.661179, -0.2092383, -13.28609, 44.55271, -51.51744),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.5313, 0.17879, 1.755826),  # 1
    (0.8994, 0.10547, None),
    (INF, 0.167, None),
    (-0.6317, 0.40124, 1.614677),
    (-0.4395, 0.09181, None),  # 5
    (0.7177, 0.19099, 1.508692),
    (0.5373, 0.22354, None),
    (INF, 0.11177, 1.516329),
    (INF, 0.09190498, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6795253B2/embodiment-2")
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
