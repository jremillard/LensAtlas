"""Viewfinder, 6 elements, angular magnification 0.45 to 0.79. Optiland 0.7.1.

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
    1: (5.666, 2.929, 1.0),
    2: (3.187, 3.555, 2.853),
    3: (1.0, 2.678, 5.917),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00054981, 6.1371e-05, -8.3405e-07),
    3: (0.0, -0.0035455, -0.00010891, -4.271e-05),
    5: (0.0, -0.0011841, 7.5238e-07, -5.441e-07),
    11: (0.0, -0.00010537, 1.3226e-06, -1.7672e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-17.8836, 1.0, 1.58362),  # 1
        (12.6197, d2, None),
        (2.9302, 2.8486, 1.4923),
        (3.0113, d4, None),
        (5.5548, 2.2399, 1.4923),  # 5
        (-36.5869, d6, None),
        (INF, 11.5, 1.4923),
        (INF, 2.0, None),
        (10.159, 30.0, 1.4923),
        (INF, 0.7, None),  # 10
        (11.6901, 2.6163, 1.4923),
        (-91.2652, 15.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144349A/embodiment-2")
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
