"""Viewfinder, 5 elements, angular magnification 0.4 to 0.75. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6
    1: (10.324, 1.674, 15.065),
    2: (3.923, 4.819, 18.32),
    3: (0.856, 4.336, 21.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00080018, -7.0979e-07, -1.8476e-06),
    5: (0.0, -0.00033777, 8.2249e-06, -5.9676e-07),
    9: (0.0, -3.2497e-05, 5.3472e-07, -8.6017e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-17.182, 1.56, 1.58362),  # 1
        (19.9285, d2, None),
        (4.7767, 3.276, 1.49216),
        (5.0369, d4, None),
        (10.502, 2.6, 1.49216),  # 5
        (-12.5581, d6, None),
        (11.4942, 33.6465, 1.49216),
        (INF, 2.1, None),
        (23.4957, 2.8, 1.49216),
        (-26.75, 16.3, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144349A/embodiment-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
