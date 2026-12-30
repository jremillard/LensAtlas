"""Endoscope objective, 4 elements, 0.79 mm, f/5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.03433099, 0.47600102, -0.95719219, 2.0261452),
    10: (0.0, 0.094958424, 0.19887186, -5.6841522, 16.851212),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.45, 1.883),  # 1
    (0.9128, 0.32, None),
    (INF, 0.86, 1.89286),
    (INF, 0.3, None),
    (INF, 1.15, 1.89286),  # 5
    (INF, 0.0, None),
    (INF, 0.035, None),
    (INF, 0.6, 1.69895),
    (-1.7856, 0.3, None),
    (2.2913, 0.85, 1.497),  # 10
    (-0.8333, 0.37, 1.92286),
    (-1.4005, 0.5285, None),
    (INF, 1.05, 1.5592),
    (INF, 1.15, 1.5592),
    (INF, 0.15, 1.51633),  # 15
    (INF, 0.0484, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9709796B2/example-4")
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
