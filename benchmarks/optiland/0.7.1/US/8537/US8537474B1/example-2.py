"""Miniature camera lens, 3 elements, 3.22 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.18825, -0.034158, -0.15469, 0.23163, -0.48206, 0.0, 0.0),
    2: (-6.9293, -0.1454, 0.046512, -0.5469, 0.52039, 0.0, 0.0),
    4: (-0.29444, 0.0020076, -1.4032e-05, 1.1989, -2.9166, 2.7713, -0.53313),
    5: (-11.502, -0.20331, 0.4956, -0.28929, 0.12067, 0.13781, -0.11198),
    6: (-4.1874, -0.20499, 0.13488, -0.060105, 0.013269, 0.0014625, -0.00077268),
    7: (-3.6626, -0.14311, 0.060169, -0.015442, -0.0027435, 0.002017, -0.00023704),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.501, 0.555, 1.544),  # 1
    (-10.979, -0.031, None),
    (INF, 0.478, None),
    (-1.299, 0.616, 1.64),
    (-2.02, 0.517, None),  # 5
    (1.456, 0.527, 1.535),
    (1.225, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.446, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8537474B1/example-2")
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
