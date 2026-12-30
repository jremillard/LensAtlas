"""Projection lens, 3 elements, 171.4 mm, f/1.33. Optiland 0.7.1.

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
    2: (0.0, 3.52063e-08, 6.10409e-12, -7.23907e-16, 2.29701e-20),
    6: (24.3864, 5.87217e-08, -9.53659e-13, 3.85776e-16, 1.60642e-21),
    7: (-1.01116, -1.15013e-07, 7.30633e-12, 4.74749e-16, 4.30875e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.49305),  # 1
    (INF, 162.0, None),
    (215.561, 27.0, 1.51841),
    (-452.921, 0.5, None),
    (427.707, 14.0, 1.49305),  # 5
    (-503.891, 177.0, None),
    (-87.458, 4.0, 1.49305),
    (INF, 4.99, None),
    (INF, 10.0, 1.54),
    (INF, 0.02304417, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889417A/embodiment-3")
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
