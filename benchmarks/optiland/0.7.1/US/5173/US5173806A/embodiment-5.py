"""Zoom viewfinder, angular magnification 0.42 to 0.77. Optiland 0.7.1.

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
    1: (7.958, 6.772, 4.0),
    2: (4.466, 2.65, 11.606),
    3: (1.0, 3.0, 14.719),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 9.7742e-05, -1.9367e-05, 8.6329e-07),
    3: (0.0, -0.00069052, 7.2214e-06, -9.4792e-07),
    8: (0.0, 8.6671e-05, 1.8992e-05, -5.9108e-07),
    14: (0.0, 5.9684e-05, -1.6497e-06, 3.6267e-08),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-14.8327, 1.0, 1.58362),  # 1
        (37.5031, d2, None),
        (8.497, 3.2732, 1.4926),
        (-8.833, 0.2, None),
        (-120.6533, 1.0, 1.4926),  # 5
        (103.0671, d6, None),
        (-10.514, 1.0, 1.58362),
        (-13.9068, d8, None),
        (10.6502, 2.8, 1.4926),
        (INF, 1.0, None),  # 10
        (31.633, 34.64, 1.4926),
        (INF, 0.41, None),
        (19.0038, 2.5, 1.4926),
        (-31.8279, 13.5, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5173806A/embodiment-5")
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
