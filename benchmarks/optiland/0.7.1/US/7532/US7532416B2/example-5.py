"""Miniature camera lens, 3 elements, 5.038 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (25.6578, -0.0651569, -0.06197, 0.00322834, -0.0917943, 0.0303517, 0.130271, -0.188547),
    3: (1.34723, -0.0289314, -0.0132113, -0.00812905, 0.0145408, -0.00242841, -0.00694103, 0.00293831),
    4: (-0.863825, 0.130469, -0.0472208, -0.0458781, 0.171, -0.190131, 0.100571, -0.0204289),
    5: (3.43006, 0.0171864, 0.0152386, 0.0102819, -0.00677267, -0.000227277, 0.000920742, -0.000170615),
    6: (-7.8682, -0.0096261, 0.000739677, 0.000203989, -6.48984e-05, 4.97891e-06, -7.77507e-08, -8.26887e-09),
    7: (1.62582, -0.0160072, 0.00182955, -0.000498787, 5.84831e-05, -3.22768e-06, 1.19122e-07, -7.79576e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.35, None),  # 1
    (4.89864, 1.1632, 1.60602),
    (-2.10663, 0.6586, None),
    (-0.95927, 0.9151, 1.58387),
    (-4.74767, 0.4043, None),  # 5
    (2.22455, 2.1242, 1.53116),
    (8.24416, 0.3, None),
    (INF, 0.43, 1.51633),
    (INF, 1.088988, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7532416B2/example-5")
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
