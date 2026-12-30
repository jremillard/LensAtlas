"""Camera lens, 7 elements, 18.28 mm, f/2.51, field 76.6 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.88622e-06, -1.42073e-07, -3.19806e-09, 1.97408e-11),
    12: (-0.16558, 0.000159985, 1.84355e-06, -2.65881e-08, 1.97333e-10),
    14: (-0.21279, 1.80877e-05, 1.25436e-07, 5.41982e-10, 1.54602e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.77, 1.2, 1.497),  # 1
    (8.251, 5.94, None),
    (-20.537, 1.2, 1.48749),
    (-96.87, 0.13, None),
    (13.535, 3.62, 1.7725),  # 5
    (-62.66, 2.0, None),
    (INF, 1.0, None),
    (21.118, 3.29, 1.788),
    (-9.881, 1.0, 1.69895),
    (18.982, 3.85, None),  # 10
    (-6.605, 1.22, 1.84666),
    (-14.621, 0.1, None),
    (-263.01, 5.44, 1.854),
    (-11.149, 12.838, None),
    (INF, 3.2, 1.5168),  # 15
    (INF, 0.5003863, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10746963B2/example-1")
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
