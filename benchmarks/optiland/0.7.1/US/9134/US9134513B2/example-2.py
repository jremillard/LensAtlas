"""Projection lens for a microparticle device, 5 elements, 19.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.99  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (-1.038328, 0.0, 0.0),
    3: (-0.6523937, 0.0, 0.0),
    10: (-5.70823, 6.02e-07, -2.59e-09),
    11: (-1.438124, 5.93e-08, -7.88e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.6, None),  # 1
    (18.20013, 7.0, 1.72),
    (7.9759, 16.10581, None),
    (16.35992, 7.000469, 1.73),
    (-93.8475, 0.954016, None),  # 5
    (INF, 11.78154, None),
    (-8.19784, 2.146288, 1.78),
    (59.29547, 5.736609, 1.68),
    (-17.3499, 0.1, None),
    (24.58653, 6.368737, 1.53),  # 10
    (-16.1125, 19.86221, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134513B2/example-2")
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
