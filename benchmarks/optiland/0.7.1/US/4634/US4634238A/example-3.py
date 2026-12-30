"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -6.1752e-08, -1.4254e-11, 9.1127e-16, 3.8428e-20),
    3: (-1.0, 1.2854e-07, -1.117e-11, -1.459e-15, 1.2194e-18),
    4: (-1.0, 3.5303e-07, -7.0666e-11, 1.4005e-14, -9.1001e-19),
    5: (-1.0, -2.581e-06, -1.2255e-09, 1.5124e-12, -7.2027e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (155.409816, 2.7, 1.492),  # 1
    (155.41, 139.0, None),
    (66.7334, 30.9, 1.492),
    (-137.722077, 77.2, None),
    (-61.580147, 3.0, 1.492),  # 5
    (INF, 2.235271, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634238A/example-3")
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
