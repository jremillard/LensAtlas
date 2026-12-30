"""Projection lens, 7 elements, 35 mm, f/4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.02, -4.4464e-06, 3.8486e-09, -1.5493e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.361, 3.2, 1.71299),  # 1
    (-23.876, 1.1, 1.8061),
    (20.005, 0.64, None),
    (44.935, 1.16, 1.60342),
    (-104.45, 0.5, None),  # 5
    (INF, 5.74, None),
    (-243.066, 6.88, 1.48749),
    (-14.574, 4.76, None),
    (-13.411, 1.62, 1.80518),
    (-30.507, 5.48, 1.51633),  # 10
    (-25.342, 10.61, None),
    (INF, 1.97, 1.49176),
    (-17.27, 11.059477, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600488A/embodiment-1")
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
