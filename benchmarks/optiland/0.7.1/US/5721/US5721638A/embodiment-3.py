"""Zoom viewfinder, angular magnification 0.32 to 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (3.493, 9.698, 1.0),
    2: (4.028, 2.144, 8.012),
    3: (1.775, 0.973, 11.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.252602, -0.0002814715, -5.939593e-05, 0.0, 0.0),
    3: (-75.32519, -0.002055144, -0.000239654, 1.182074e-05, -2.041804e-07),
    4: (-110.5365, 0.001990969, -0.0005777878, 4.361359e-05, -1.182438e-06),
    5: (-49.41326, 0.001682265, -0.0001810961, 9.707358e-06, -2.196872e-07),
    12: (-989.9499, 0.005217551, -0.0004040185, 1.783187e-05, -3.293973e-07),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (17.151, 1.1, 1.492),  # 1
        (8.377, d2, None),
        (-28.228, 1.3, 1.492),
        (13.656, d4, None),
        (13.062, 1.77, 1.73077),  # 5
        (-10.883, 0.1, None),
        (-12.446, 0.85, 1.84666),
        (27.906, 2.39, 1.48749),
        (-7.043, d9, None),
        (INF, 14.3, 1.5168),  # 10
        (INF, 0.7, None),
        (8.096, 2.0, 1.492),
        (26.621, 3.06, None),
        (INF, 23.9, 1.5168),
        (INF, 1.85, None),  # 15
        (26.415, 3.3, 1.67003),
        (-7.062, 0.83, 1.74077),
        (-20.939, 15.84, None),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5721638A/embodiment-3")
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
