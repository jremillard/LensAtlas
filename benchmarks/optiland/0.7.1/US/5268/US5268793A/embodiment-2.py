"""Zoom lens, 7 elements, 40.1 to 5.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d19
    1: (23.569, 1.4, 6.5, 1.7, 4.210186),
    2: (19.277, 5.693, 3.601, 4.599, 4.210356),
    3: (1.2, 23.769, 4.368, 3.832, 4.210678),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00019461, 9.3836e-06, -3.6989e-07, 9.5343e-09),
    10: (0.0, -0.00013143, -2.3601e-06, 8.3517e-08, -2.3775e-09),
    15: (0.0, 1.16e-05, -8.241e-07, -1.4039e-08, -2.0159e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (24.475, 1.2, 1.8335),  # 1
        (16.503, 1.0, None),
        (17.905, 3.9, 1.7725),
        (622.688, d4, None),
        (-71.138, 1.0, 1.7725),  # 5
        (6.489, 2.4, None),
        (18.772, 1.9, 1.8335),
        (42.748, d8, None),
        (INF, d9, None),
        (18.243, 3.1, 1.7725),  # 10
        (147.617, 3.0, None),
        (25.679, 1.1, 1.8335),
        (9.418, 1.5, None),
        (16.625, 3.3, 1.713),
        (-11.38, d15, None),  # 15
        (INF, 4.84, 1.5168),
        (INF, 2.6, None),
        (INF, 0.59, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268793A/embodiment-2")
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
