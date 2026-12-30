"""Projection lens, 10 elements, 56.408 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-40.2603, -7.81059e-07, 1.52193e-09, -7.58747e-13, 2.44728e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (145.383, 9.0, 1.51825),  # 1
    (1845.534, 0.2, None),
    (93.695, 3.0, 1.59143),
    (47.121, 14.7, None),
    (113.826, 3.0, 1.6966),  # 5
    (47.82, 39.69, None),
    (-54.018, 2.0, 1.6966),
    (37.545, 9.0, 1.62408),
    (-56.483, 79.95, None),
    (-132.019, 2.0, 1.79192),  # 10
    (241.207, 8.5, 1.51825),
    (-71.42, 0.3, None),
    (-311.482, 6.7, 1.51825),
    (-114.074, 0.2, None),
    (176.276, 8.5, 1.51825),  # 15
    (-137.44, 165.0, None),
    (INF, 8.0, 1.49383),
    (-96.369, 8.462449, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/table-12")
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
