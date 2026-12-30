"""Plastic telephoto lens for an instant camera, 3 elements, 114.3 mm, f/9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 5.93627e-06, -8.38722e-10, -2.08289e-11, 2.4179e-14),
    4: (-1.0, 8.53173e-06, 2.16075e-07, -9.51837e-10, -2.63674e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.86338, 6.5532, 1.49),  # 1
    (3184.2964, 1.7018, None),
    (-145.39412, 5.0292, 1.59),
    (16.91759, 5.2324, None),
    (45.03075, 1.2954, 1.59),  # 5
    (-112.97869, 1.27, None),
    (INF, 92.05654, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4105308A/example-1")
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
out["back_focus"] = None  # this program cannot calculate it
print(json.dumps(out))
