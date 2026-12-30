"""Dot projector lens, 3 lenses, 4.4716 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 6  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.8536, 0.8827, -1.3483, -1.6544, 28.235, -95.399, 148.56, -94.57),
    2: (28.006, -0.037555, 0.75176, -12.964, 82.863, -261.82, 387.43, -228.31),
    3: (-15.916, -5.4554, 33.977, 47.973, -9924.0, 169340.0, -1252700.0, 3466200.0),
    4: (4.8551, -0.14772, 5.9549, -14.205, -988.1, 17467.0, -113480.0, 258270.0),
    5: (-15.456, -0.049533, 0.077808, -0.45691, 3.7734, -10.37, 14.689, -8.0578),
    6: (-0.28443, -0.00522, -0.17555, 1.3544, -5.7844, 13.717, -16.713, 8.6155),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.840424, 0.566, 1.6337),  # 1
    (3.753803, 0.749, None),
    (-0.76958, 0.245, 1.7399),
    (1.597125, 0.67, None),
    (-3.43374, 0.57, 1.7399),  # 5
    (-0.96333, 399.64, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996447B2/embodiment-2")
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
