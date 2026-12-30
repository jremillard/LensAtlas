"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-57.1295, -0.025251, -0.0069876, 0.0016384, 0.0),
    4: (0.0, 0.0017795, 0.017628, -0.011189, 0.0),
    6: (-99.1171, 0.032617, 0.011567, -0.0010656, 0.0),
    7: (-0.764, 0.00029521, 0.011174, 0.0031097, 0.0),
    8: (-4.001, -0.012496, -0.00021672, 0.00094245, -0.00015277),
    9: (-1.9604, -0.035863, 0.0065338, -0.00052745, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.6049, 0.8143, 1.52542),  # 1
    (-3.0451, 0.2, None),
    (INF, 0.15, None),
    (-17.4641, 0.6, 1.58423),
    (3.4233, 0.3383, None),  # 5
    (-6.509, 0.8658, 1.52542),
    (-2.2473, 0.2, None),
    (1.9371, 0.9213, 1.52542),
    (1.6318, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.7103, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-8")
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
