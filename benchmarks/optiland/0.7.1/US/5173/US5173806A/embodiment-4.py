"""Zoom viewfinder, angular magnification 0.42 to 0.77. Optiland 0.7.1.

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
    1: (8.031, 7.193, 4.0),
    2: (4.707, 1.997, 12.525),
    3: (1.0, 1.0, 17.214),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -3.6915e-05, -1.3324e-05, 5.1691e-07),
    3: (0.0, -0.00055202, 3.9591e-06, -2.2267e-07),
    6: (0.0, -4.1369e-05, 2.3713e-05, -5.8635e-07),
    12: (0.0, 5.9684e-05, -1.6497e-06, 3.6267e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-18.0379, 1.0, 1.58362),  # 1
        (34.8796, d2, None),
        (10.0057, 3.476, 1.4926),
        (-9.223, d4, None),
        (18.7127, 1.0, 1.58362),  # 5
        (12.1769, d6, None),
        (10.7107, 2.8, 1.4926),
        (INF, 1.0, None),
        (31.633, 34.64, 1.4926),
        (INF, 0.41, None),  # 10
        (19.0038, 2.5, 1.4926),
        (-31.8279, 13.5, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5173806A/embodiment-4")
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
