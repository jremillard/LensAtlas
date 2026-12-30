"""Viewfinder, 7 elements, angular magnification 0.49 to 1.13. Optiland 0.7.1.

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
    1: (11.029, 1.728, 1.466),
    2: (5.768, 4.559, 3.895),
    3: (1.0, 3.855, 9.367),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00018872, 1.8942e-05, -7.7279e-07),
    3: (0.0, -0.00090226, 5.5752e-06, -1.4667e-06),
    7: (0.0, -0.00028709, -4.3221e-06, -1.5985e-07),
    13: (0.0, -0.00012848, 4.336e-07, -8.5149e-09),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-19.96, 1.0, 1.58362),  # 1
        (21.8554, d2, None),
        (5.2373, 2.5594, 1.4923),
        (-29.3871, 0.2, None),
        (10.6419, 1.5565, 1.58362),  # 5
        (4.3859, d6, None),
        (6.7023, 1.5147, 1.4923),
        (18.9477, d8, None),
        (INF, 11.5, 1.4923),
        (INF, 2.0, None),  # 10
        (10.6666, 30.0, 1.4923),
        (INF, 0.7, None),
        (11.8454, 2.2473, 1.4923),
        (-82.8135, 15.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144349A/embodiment-1")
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
