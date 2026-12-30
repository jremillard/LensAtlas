"""Zoom lens, 9 elements, 5.4 to 16 mm, f/2.5 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d8, d16, d20
    1: (20.857, 2.505, 0.001248),
    2: (6.792, 7.205, 0.004646),
    3: (2.222, 11.731, 0.008702),
}

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, -0.000817, -6.24e-05),
    17: (0.0, 4.46e-05, 1.99e-06),
}  # fmt: skip


def rows(d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (55.142, 2.54, 1.58913),  # 1
        (-133.765, 0.2, None),
        (34.341, 1.13, 1.83481),
        (10.711, 2.13, None),
        (161.643, 1.0, 1.804),  # 5
        (8.99, 1.92, None),
        (11.654, 2.08, 1.80518),
        (39.607, d8, None),
        (INF, 0.7, None),
        (13.234, 1.36, 1.6968),  # 10
        (-212.728, 0.2, None),
        (6.231, 1.96, 1.58913),
        (41.951, 3.03, 1.80518),
        (4.989, 0.49, None),
        (14.131, 1.55, 1.58913),  # 15
        (-250.752, d16, None),
        (29.549, 1.73, 1.6935),
        (-71.959, 3.442, None),
        (INF, 1.8, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6522476B2/embodiment-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
