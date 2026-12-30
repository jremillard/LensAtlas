"""Endoscope objective, 3 elements, 1.001 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.22281, -0.012062, -0.05432),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.5, 1.883),  # 1
    (0.9742, 1.12, None),
    (1.3171, 0.7, 1.883),
    (3.3918, 0.24, None),
    (5.4887, 0.49, 1.755),  # 5
    (-1.7388, 0.02, None),
    (INF, 0.5, 1.52),
    (INF, 0.02, None),
    (INF, 0.33, 1.52287),
    (INF, 0.75, None),  # 10
    (INF, 0.82, 1.51633),
    (INF, -0.077409, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-12")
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
