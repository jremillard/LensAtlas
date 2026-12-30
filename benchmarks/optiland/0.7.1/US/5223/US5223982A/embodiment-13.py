"""Endoscope objective, 3 elements, 1 mm, f/2.536. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    7: (0.0, 0.28326),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3234, 1.883),  # 1
    (0.921, 0.8003, None),
    (1.2745, 0.8084, 1.80518),
    (7.4446, 0.4042, None),
    (INF, 0.0243, None),  # 5
    (1.2714, 0.5012, 1.7725),
    (91.2505, 0.1617, None),
    (INF, 0.5012, 1.52),
    (INF, 0.0243, None),
    (INF, 0.3234, 1.52287),  # 10
    (INF, 0.2183, None),
    (INF, 0.8084, 1.51633),
    (INF, -0.05768433, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-13")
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
