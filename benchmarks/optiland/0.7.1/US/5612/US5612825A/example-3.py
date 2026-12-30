"""Zoom lens, 12 elements, 1 to 12 mm, f/1.8 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d25
    1: (0.18, 4.03, 1.74, 0.4000818),
    2: (2.56, 1.65, 0.74, 1.405876),
    3: (3.95, 0.26, 1.51, 0.6401949),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.65, -0.03054, -0.004716, -0.001599, 0.000843),
}  # fmt: skip


def rows(d5, d11, d18, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (9.585, 0.255, 1.84666),  # 1
        (5.063, 1.139, 1.60311),
        (-43.248, 0.039, None),
        (4.105, 0.599, 1.713),
        (9.849, d5, None),  # 5
        (7.587, 0.117, 1.883),
        (1.244, 0.52, None),
        (-2.307, 0.117, 1.7725),
        (2.307, 0.15, None),
        (2.77, 0.353, 1.84666),  # 10
        (-11.822, d11, None),
        (INF, 0.216, None),
        (3.405, 0.52, 1.58313),
        (-10.29, 0.029, None),
        (2.513, 0.601, 1.63854),  # 15
        (-5.548, 0.123, None),
        (7.406, 0.137, 1.76182),
        (1.539, d18, None),
        (7.393, 0.255, 1.51633),
        (-10.413, 0.029, None),  # 20
        (3.628, 0.117, 1.80518),
        (2.447, 0.392, 1.51633),
        (-12.05, 0.589, None),
        (INF, 0.982, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5612825A/example-3")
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
