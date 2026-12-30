"""Zoom lens, 8 elements, 1 to 5.56 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (0.19, 1.91, 1.06, 1.010645),
    2: (1.93, 0.85, 0.77, 1.304474),
    3: (2.96, 0.22, 1.11, 0.961056),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.002508, -0.0004071, -6.829e-05),
    4: (0.0, 0.004433, -1.799e-05, -2.63e-05),
    11: (0.0, -0.0611, -0.01769, -0.00849),
    16: (0.0, 0.0337, 0.001108, -0.0975),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (5.439, 0.139, 1.80518),  # 1
        (2.919, 0.107, None),
        (2.426, 0.731, 1.60311),
        (-7.329, d4, None),
        (-11.774, 0.086, 1.834),  # 5
        (0.979, 0.242, None),
        (-1.647, 0.086, 1.53172),
        (1.196, 0.247, 1.84666),
        (-13.072, d9, None),
        (INF, 0.14, None),  # 10
        (1.369, 0.301, 1.51633),
        (9.697, d12, None),
        (2.054, 0.086, 1.84666),
        (1.028, 0.016, None),
        (1.087, 0.462, 1.60311),  # 15
        (-2.475, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-18")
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
