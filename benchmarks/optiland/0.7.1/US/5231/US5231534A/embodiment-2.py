"""Zoom viewfinder, angular magnification 0.42 to 0.76. Optiland 0.7.1.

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
    1: (3.989, 3.417, 1.0),
    2: (1.916, 2.717, 3.773),
    3: (0.933, 1.0, 6.473),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0011968, -1.1931e-05, -7.3834e-06),
    3: (0.0, -0.0011077, 5.5752e-05, -1.5633e-05),
    5: (0.0, -0.0011892, -3.0248e-05, 5.2155e-06),
    11: (0.0, -0.00012684, -1.0063e-06, 5.7479e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-10.142, 1.0, 1.58362),  # 1
        (6.701, d2, None),
        (6.12, 1.473, 1.4923),
        (-83.914, d4, None),
        (16.199, 4.121, 1.4923),  # 5
        (-7.115, d6, None),
        (-18.562, 18.4, 1.4923),
        (INF, 1.0, None),
        (10.446, 29.257, 1.4923),
        (INF, 1.5, None),  # 10
        (10.642, 4.796, 1.4923),
        (301.756, 15.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5231534A/embodiment-2")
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
