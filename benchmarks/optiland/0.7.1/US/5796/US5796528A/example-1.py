"""Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.5592e-06, 2.8708e-05, 1.0675e-05, -9.2566e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.8851, 1.8, 1.84666),  # 1
    (336.9061, 0.25, None),
    (9.0262, 0.75, 1.57501),
    (2.5636, 4.9923, None),
    (INF, 2.8885, None),  # 5
    (-10.6871, 2.5116, 1.56384),
    (-5.4539, 0.3493, None),
    (9.1827, 5.7, 1.56384),
    (-4.8522, 0.85, 1.84666),
    (-8.4474, 1.5, None),  # 10
    (INF, 1.6, 1.51633),
    (INF, 2.3, 1.54771),
    (INF, 1.5, None),
    (INF, 0.75, 1.48749),
    (INF, 1.198682, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5796528A/example-1")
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
