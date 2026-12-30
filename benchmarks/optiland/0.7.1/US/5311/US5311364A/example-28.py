"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.008429, -5.04034e-07, 2.12374e-09, -3.7809e-12, -1.19472e-13),
    4: (-0.016752, -1.53051e-06, -7.31268e-09, -3.14188e-12, 6.02591e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.088, 7.415, 1.816),  # 1
    (98.79, 2.717, 1.84666),
    (36.594, 0.224, None),
    (14.544, 2.322, 1.84666),
    (10.315, 10.12, None),  # 5
    (-8.538, 1.952, 1.84666),
    (-10.891, 0.245, None),
    (-90.225, 2.136, 1.84666),
    (150.464, 5.473, 1.816),
    (-20.38, 27.071, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.132629, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-28")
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
