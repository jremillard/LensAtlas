"""Viewfinder, 5 elements, angular magnification 0.487 to 0.896. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (0.676, 13.513),
    2: (7.632, 2.464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.1779, -2.90187e-06, 1.11976e-08, 5.17127e-10, -2.78881e-12),
    2: (-112.403, -3.69808e-05, 3.69766e-07, -1.17404e-09, 7.51071e-13),
    3: (-96.5595, -0.000176477, 3.54923e-06, -2.39254e-08, 5.65043e-11),
    4: (-0.477, 0.000302017, -7.44094e-06, 1.70802e-07, 5.98925e-10),
    5: (76.1502, 4.66821e-05, 6.65103e-06, -9.15617e-08, 2.25245e-09),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (24.256, 5.157, 1.49186),  # 1
        (-42.915, d2, None),
        (-22.352, 1.4, 1.49186),
        (10.308, d4, None),
        (-53.776, 1.0, 1.49186),  # 5
        (33.029, 9.235, None),
        (INF, 0.5, 1.49186),
        (INF, 0.5, None),
        (35.034, 1.518, 1.49186),
        (-29.432, 11.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5052787A/example-1")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
print(json.dumps(out))
