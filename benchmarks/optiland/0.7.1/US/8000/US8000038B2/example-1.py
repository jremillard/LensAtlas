"""Miniature camera lens, 4 elements, 2.955 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.00608, -0.00468, 0.0908, -0.098, -0.525, -0.608, 5.71),
    4: (5.15, 0.0741, 0.147, 0.0791, 0.148, -1.24, -1.42),
    5: (-47.1, -0.0785, -0.0445, -0.0247, -3.66e-06, 0.012, 0.0139),
    8: (0.412, -0.0653, -0.0239, -0.00817, 0.00268, -0.00128, -0.000539),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.911, 0.29, 1.5071),  # 1
    (INF, 0.39, 1.48749),
    (INF, 0.11, 1.5737),
    (1.564, 0.684, None),
    (3.611, 0.115, 1.5071),  # 5
    (INF, 0.304, 1.48749),
    (INF, 0.355, 1.5071),
    (5.353, 0.928, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8000038B2/example-1")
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
