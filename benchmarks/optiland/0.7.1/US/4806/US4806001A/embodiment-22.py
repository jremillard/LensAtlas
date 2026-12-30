"""Endoscope objective, 6 elements, 1 mm, f/3.033. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.064518, -0.0381),
    10: (0.0, 0.10921, 0.0),
    12: (0.0, 0.0082721, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.1525, 0.4507, 1.883),  # 1
    (1.2907, 1.9824, None),
    (6.0185, 0.6489, 1.72342),
    (-5.3701, 0.005, None),
    (INF, 0.0988, None),  # 5
    (9.8733, 0.7706, 1.6583),
    (-2.1176, 0.3606, 1.80518),
    (-1.7128, 0.3216, None),
    (-1.6356, 0.2704, 1.84666),
    (-1.6634, 0.1352, None),  # 10
    (-3.0982, 0.631, 1.51633),
    (-1.5977, 0.9086, None),
    (INF, 0.4507, 1.51633),
    (INF, -0.07766042, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-22")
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
