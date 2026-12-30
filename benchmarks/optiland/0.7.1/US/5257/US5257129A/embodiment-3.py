"""Zoom viewfinder, angular magnification 0.36 to 0.85. Optiland 0.7.1.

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
    1: (8.07, 14.403, 9.231),
    2: (4.893, 9.102, 17.708),
    3: (4.423, 1.8, 25.48),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0018516, -1.4519e-05, -1.7343e-06),
    3: (0.0, -0.00073449, -6.4918e-06, -4.6454e-07),
    7: (0.0, -0.00015786, -8.1448e-07, 4.1679e-08),
    13: (0.0, -0.00012848, -4.336e-07, -8.5149e-09),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-20.3447, 1.0, 1.58362),  # 1
        (4.8808, d2, None),
        (5.8196, 2.7938, 1.4923),
        (-24.5888, 0.2, None),
        (12.5101, 1.5, 1.58362),  # 5
        (5.8819, d6, None),
        (13.581, 2.0134, 1.4923),
        (-20.2297, d8, None),
        (30.0, 11.5, 1.4923),
        (INF, 1.5088, None),  # 10
        (24.1137, 28.0, 1.4923),
        (INF, 0.7, None),
        (15.8349, 2.2744, 1.4923),
        (-31.5918, 15.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257129A/embodiment-3")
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
