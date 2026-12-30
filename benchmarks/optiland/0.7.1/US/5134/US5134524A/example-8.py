"""Zoom lens, 11 elements, 1 to 5.57 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d23
    1: (0.22, 1.27, 0.67, 0.930459),
    2: (1.96, 0.53, 0.48, 1.118818),
    3: (2.99, 0.1, 0.96, 0.640732),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, 0.07957, -0.03245, 0.02874),
}  # fmt: skip


def rows(d5, d10, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (10.13, 0.139, 1.80518),  # 1
        (3.702, 0.526, 1.51633),
        (-10.679, 0.021, None),
        (2.925, 0.354, 1.65844),
        (9.619, d5, None),  # 5
        (41.703, 0.086, 1.834),
        (0.806, 0.23, None),
        (-0.955, 0.086, 1.51823),
        (1.295, 0.247, 1.84666),
        (-3.49, d10, None),  # 10
        (INF, 0.09, None),
        (4.396, 0.333, 1.6968),
        (-1.8, 0.066, None),
        (-1.383, 0.086, 1.80518),
        (-3.529, 0.016, None),  # 15
        (1.871, 0.161, 1.51633),
        (6.281, d17, None),
        (3.08, 0.086, 1.84666),
        (1.467, 0.024, None),
        (1.61, 0.462, 1.62299),  # 20
        (-1.903, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-8")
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
