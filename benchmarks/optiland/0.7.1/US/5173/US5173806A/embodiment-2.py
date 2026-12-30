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
    1: (8.368, 5.086, 1.0),
    2: (5.327, 2.576, 6.541),
    3: (1.0, 1.0, 12.451),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -2.9314e-05, -6.5992e-05, 1.007e-05),
    4: (0.0, 0.00086082, 9.3316e-06, 2.1507e-07),
    6: (0.0, -0.00017827, -4.1289e-06, 3.2563e-07),
    12: (0.0, 5.9684e-05, -1.6497e-06, 3.6267e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-24.5704, 1.0, 1.58362),  # 1
        (287.6149, d2, None),
        (7.6144, 6.7546, 1.4926),
        (-8.5293, d4, None),
        (-10.386, 1.0, 1.58362),  # 5
        (294.3148, d6, None),
        (11.5522, 2.8, 1.4926),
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
    lens = Optic("US5173806A/embodiment-2")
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
