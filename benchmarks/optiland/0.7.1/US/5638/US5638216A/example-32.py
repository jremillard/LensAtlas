"""Zoom lens, 10 elements, 1 to 7.8 mm, f/1.86 to 2.55. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d18, d22
    1: (0.17, 2.26, 0.71, 0.39, 0.2207562),
    2: (1.42, 1.01, 0.37, 0.72, 0.2305163),
    3: (2.16, 0.27, 0.71, 0.38, 0.219595),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.284974, -0.0223352, -0.00854922, -0.0034106, 0.00309926),
    17: (-0.262806, -0.00971989, 0.017911, 0.0649206, -0.0173419),
    18: (-4.95403, -0.0242624, 0.00841309, 0.0140425, -0.121634),
}  # fmt: skip


def rows(d5, d11, d14, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (6.8897, 0.1932, 1.80518),  # 1
        (2.9456, 0.8977, 1.60311),
        (-61.6571, 0.0341, None),
        (2.815, 0.5227, 1.7725),
        (9.4706, d5, None),  # 5
        (6.4358, 0.1136, 1.804),
        (1.0032, 0.3636, None),
        (-1.8795, 0.1136, 1.6968),
        (1.4444, 0.2045, None),
        (1.9168, 0.2386, 1.84666),  # 10
        (7.6532, d11, None),
        (INF, 0.25, None),
        (1.58153, 0.6477, 1.58313),
        (-19.2196, d14, None),
        (1.9545, 0.1136, 1.84666),  # 15
        (0.9991, 0.0295, None),
        (1.05683, 0.7727, 1.60311),
        (-2.62575, d18, None),
        (-4.1195, 0.1364, 1.801),
        (12.8651, 0.5227, None),  # 20
        (INF, 0.9091, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-32")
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
