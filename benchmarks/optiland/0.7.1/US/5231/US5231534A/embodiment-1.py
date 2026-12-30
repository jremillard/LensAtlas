"""Zoom viewfinder, angular magnification 0.45 to 1.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (12.296, 1.782, 1.957),
    2: (5.823, 4.643, 5.569),
    3: (1.851, 2.961, 11.223),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0001448, -8.142e-06, 5.918e-07),
    3: (0.0, -0.00077814, -5.5677e-06, -5.3661e-07),
    7: (0.0, -0.00029784, 2.074e-06, -2.1629e-07),
    13: (0.0, -7.1782e-05, -1.463e-06, 3.1012e-08),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-13.136, 1.0, 1.58362),  # 1
        (13.736, d2, None),
        (5.61, 4.175, 1.4923),
        (-43.859, 1.022, None),
        (9.818, 1.293, 1.58362),  # 5
        (4.925, d6, None),
        (6.933, 1.797, 1.4923),
        (-75.432, d8, None),
        (-10.84, 11.412, 1.4923),
        (-79.78, 1.92, None),  # 10
        (10.459, 29.781, 1.4923),
        (INF, 0.7, None),
        (12.684, 2.078, 1.4923),
        (-54.879, 15.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5231534A/embodiment-1")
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
