"""Miniature camera lens, 3 elements, 2.59 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.80543, -0.21658, 0.60579, -6.0868, 15.561, -19.055, 0.0),
    2: (15.547, -0.27625, -0.59411, 2.1989, -8.0073, 8.9644, 0.0),
    4: (0.01959, -0.22458, 1.5482, -1.7047, 3.389, -11.143, 15.263),
    5: (-0.93933, -0.34954, 1.2794, -0.99347, 0.66786, -0.1941, -0.12358),
    6: (-2.391, -0.26365, 0.18296, -0.069434, 0.011689, 0.00017964, -0.00023055),
    7: (-1.8965, -0.3051, 0.19734, -0.076169, 0.014147, -0.00073411, -9.3955e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.642, 0.376, 1.544),  # 1
    (-4.74, -0.034, None),
    (INF, 0.46, None),
    (-1.175, 0.423, 1.634),
    (-2.095, 0.493, None),  # 5
    (0.781, 0.385, 1.544),
    (0.803, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.267, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8797658B2/embodiment-8")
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
