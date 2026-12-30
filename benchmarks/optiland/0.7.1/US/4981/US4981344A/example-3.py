"""Symmetric wide-angle copying lens, 140 mm F/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.3312e-08, 4.0841e-12, 7.925e-16, 1.1093e-16, 0.0),
    2: (0.0, 1.2169e-18, 4.9885e-19, 7.0215e-20, 5.5175e-17, 2.5278e-19),
    16: (0.0, -1.2169e-18, -4.9885e-19, -7.0215e-20, -5.5175e-17, -2.5278e-19),
    17: (0.0, 4.3312e-08, -4.0841e-12, -7.925e-16, -1.1093e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-289.649, 2.328, 1.59551),  # 1
    (269.528, 1.394, None),
    (30.647, 7.084, 1.765),
    (57.742, 1.996, None),
    (39.502, 2.131, 1.683),  # 5
    (23.066, 3.101, None),
    (59.905, 4.336, 1.717),
    (131.097, 4.207, None),
    (INF, 4.207, None),
    (-131.097, 4.336, 1.717),  # 10
    (-59.905, 3.101, None),
    (-23.066, 2.131, 1.683),
    (-39.502, 1.996, None),
    (-57.742, 7.084, 1.765),
    (-30.647, 1.394, None),  # 15
    (-269.528, 2.328, 1.59551),
    (289.649, 255.827, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-3")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
