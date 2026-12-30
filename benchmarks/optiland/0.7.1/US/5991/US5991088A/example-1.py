"""Illumination lens of a lithography machine with an aspheric plate, 191.661 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 2.67464e-07, -4.37472e-11, 1.28068e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 69.1, None),  # 1
    (82.114, 8.5, 1.508456),
    (70.0, 20.0, None),
    (106.227, 22.0, 1.508456),
    (583.427, 1.0, None),  # 5
    (123.864, 9.0, 1.508456),
    (114.431, 140.2, None),
    (133.538, 39.5, 1.508456),
    (-214.674, 1.9, None),
    (364.832, 8.5, 1.508456),  # 10
    (193.139, 27.4, None),
    (INF, 8.0, 1.508456),
    (INF, 28.9, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991088A/example-1")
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
