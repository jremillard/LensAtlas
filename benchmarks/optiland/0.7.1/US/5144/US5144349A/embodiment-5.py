"""Viewfinder, 12 elements, angular magnification 0.41 to 1.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (20.788, 1.751, 0.449),
    2: (9.183, 8.046, 5.759),
    3: (0.459, 3.934, 18.595),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00016016, -2.0408e-06, 6.8511e-08),
    3: (0.0, -0.00050618, 4.0113e-07, -3.9997e-07),
    7: (0.0, -0.00024422, -4.7637e-06, 2.1689e-07),
    13: (0.0, -0.0004498, -7.8358e-06, -1.8367e-08),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-77.1642, 1.0, 1.58362),  # 1
        (16.4835, d2, None),
        (6.0138, 3.3, 1.4926),
        (INF, 0.3, None),
        (16.8673, 1.5053, 1.58362),  # 5
        (5.6579, d6, None),
        (9.395, 1.9067, 1.4926),
        (61.9176, d8, None),
        (20.9914, 14.5, 1.4926),
        (-12.9629, 1.5, None),  # 10
        (INF, 30.0, 1.4926),
        (-66.3806, 0.3, None),
        (6.4227, 2.4035, 1.4926),
        (52.2278, 0.1089, None),
        (4.5066, 3.0, 1.4926),  # 15
        (29.5073, 0.8876, None),
        (-19.5167, 1.5, 1.80518),
        (3.3644, 1.0, None),
        (14.1612, 12.0, 1.4926),
        (-7.0505, 4.8013, None),  # 20
        (8.3199, 3.8, 1.4926),
        (19.2157, 22.5318, None),
        (63.8227, 2.9, 1.4926),
        (-10.8033, 15.0, None),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144349A/embodiment-5")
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
