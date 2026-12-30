"""Zoom viewfinder, angular magnification 0.36 to 0.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.34, 13.84, 0.5),
    2: (4.157, 10.746, 7.784),
    3: (4.127, 3.53, 15.029),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00059278, -1.6171e-05, 6.952e-07),
    3: (0.0, -0.00079977, 6.4308e-06, -2.3514e-06),
    5: (0.0, -5.0483e-05, -2.3564e-06, 1.0484e-07),
    7: (0.0, -0.00010553, 3.989e-06, -8.5819e-08),
    11: (0.0, -6.6373e-05, 1.4072e-07, -5.9412e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (54.6124, 1.0, 1.58362),  # 1
        (7.3448, d2, None),
        (4.2291, 1.5, 1.4923),
        (4.9451, d4, None),
        (22.357, 2.8131, 1.4923),  # 5
        (-15.9292, d6, None),
        (13.8872, 20.5, 1.4923),
        (INF, 1.0, None),
        (INF, 25.0, 1.4923),
        (INF, 1.3916, None),  # 10
        (19.0006, 4.8975, 1.4923),
        (-20.7486, 18.9969, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257129A/embodiment-1")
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
