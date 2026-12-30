"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.08539, 0.21454, -0.67874, 0.71918),
    3: (-3.2699, -0.094083, 0.021539, -0.0047321, 0.0061547),
    4: (11.3618, -0.025013, -0.017135, 0.024028, -0.0025184),
    5: (-8.0182, -0.064582, 0.044917, -0.018056, 0.0015135),
    6: (0.0, -0.072737, 0.067906, -0.018897, 0.00025877),
    7: (-2.9885, -0.045662, 0.00042454, 0.0069167, -0.0011382),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-11.15, 1.7182, 1.52542),
    (-0.7398, 0.1176, None),
    (-5.1048, 0.6, 1.70514),
    (0.963, 0.4287, None),  # 5
    (52.7268, 1.1705, 1.65156),
    (-1.7038, 1.0, None),
    (INF, 1.5, 1.51633),
    (INF, 0.5257, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-3-lens-table-7")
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
