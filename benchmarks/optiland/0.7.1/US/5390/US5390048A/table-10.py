"""Projection lens, 10 elements, 60.345 mm, f/4. Optiland 0.7.1.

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
    18: (-39.8925, -9.86547e-07, 3.07179e-10, -2.07551e-13, 1.21892e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.348, 3.0, 1.51825),  # 1
    (50.197, 15.0, None),
    (155.383, 10.0, 1.65222),
    (-216.061, 0.85, None),
    (97.077, 3.0, 1.68081),  # 5
    (31.614, 20.0, None),
    (-1431.057, 9.78, 1.65222),
    (-44.882, 2.0, 1.68081),
    (397.165, 79.77, None),
    (-364.035, 2.0, 1.81265),  # 10
    (145.998, 7.6, 1.51825),
    (-97.325, 1.7, None),
    (-426.566, 5.4, 1.51825),
    (-92.399, 0.2, None),
    (422.296, 8.0, 1.51825),  # 15
    (-120.257, 165.0, None),
    (INF, 7.0, 1.49383),
    (-89.525, 8.443928, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/table-10")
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
