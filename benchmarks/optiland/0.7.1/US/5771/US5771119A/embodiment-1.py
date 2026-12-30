"""Zoom viewfinder, angular magnification 0.36 to 1.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (2.575, 17.436, 4.75),
    2: (7.476, 10.047, 7.237),
    3: (6.254, 2.866, 15.635),
}

ASPHERES = {  # surface: K, A4, A6
    2: (1.449415553, 0.0001600382072755, 0.0),
    4: (-5.149814004, 0.0, 0.0),
    5: (-7.739281205, 9.930074927172e-05, -1.734781045049e-06),
    12: (-6.417304855, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 2.5, 1.49176),  # 1
        (-16.95, d2, None),
        (-12.78, 1.0, 1.49176),
        (9.33, d4, None),
        (12.18, 3.24, 1.49176),  # 5
        (-12.04, d6, None),
        (INF, 11.0, None),
        (12.93, 4.5, 1.49176),
        (INF, 4.8, None),
        (INF, 25.4, 1.49176),  # 10
        (INF, 2.48, None),
        (24.27, 2.7, 1.49176),
        (-24.44, 17.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5771119A/embodiment-1")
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
