"""Camera lens, 5 elements, 31.82 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.464885, 3.164547e-05, 9.715045e-08, 2.986636e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.891, 3.47, 1.70875),  # 1
    (42.004, 0.33, None),
    (12.897, 1.97, 1.75211),
    (9.206, 5.08, None),
    (INF, 5.08, None),  # 5
    (-9.077, 0.66, 1.80518),
    (-142.976, 0.23, None),
    (-63.55, 3.5, 1.883),
    (-13.119, 1.3, None),
    (-591.202, 3.51, 1.883),  # 10
    (-23.755, 21.44, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8427765B2/embodiment-6")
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
