"""Endoscope objective, 5 elements, 0.975 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.049  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (24.858, -0.701, 18.219, -85.837),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.223, 1.768),  # 1
    (0.83, 0.404, None),
    (-1.873, 0.263, 1.883),
    (-1.845, 0.062, None),
    (INF, 0.023, None),  # 5
    (INF, 0.306, None),
    (INF, 0.701, 1.883),
    (-1.124, 0.046, None),
    (3.064, 0.751, 1.518),
    (-0.894, 0.231, 1.923),  # 10
    (-3.183, 0.738, None),
    (INF, 0.239, 1.523),
    (INF, 0.023, None),
    (INF, 0.239, 1.51),
    (INF, 0.038, None),  # 15
    (INF, 0.385, 1.516),
    (INF, 0.015, 1.51),
    (INF, 0.5, 1.506),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724230B2/example-6")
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
