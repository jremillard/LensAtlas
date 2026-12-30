"""Endoscope objective, 6 elements, 1 mm, f/3.035. Optiland 0.7.1.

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
    2: (0.0, 0.059267, -0.029531),
    12: (0.0, 0.10652, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.8908, 0.5105, 1.883),  # 1
    (1.583, 2.1049, None),
    (7.1003, 0.7497, 1.72342),
    (-6.1767, 0.0056, None),
    (INF, 0.1188, None),  # 5
    (12.6805, 0.993, 1.6583),
    (-1.2573, 0.4084, 1.80518),
    (-2.0394, 0.2964, None),
    (-1.4831, 0.3063, 1.84666),
    (-1.6611, 0.1532, None),  # 10
    (8.1827, 0.7147, 1.51633),
    (-1.8839, 1.0291, None),
    (INF, 0.5105, 1.51633),
    (INF, -0.0682122, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-20")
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
