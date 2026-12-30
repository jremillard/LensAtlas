"""Zoom lens, 11 elements, 1 to 7.6 mm, f/2.25 to 3.15. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d11, d21
    1: (0.14, 1.65, 0.48, 0.7910151),
    2: (1.97, 0.72, 0.35, 1.167223),
    3: (2.45, 0.21, 0.21, 0.7942866),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.0034669, -0.000426381, -0.000357509),
    12: (0.0, -0.112648, -0.0398839, -0.0125664),
}  # fmt: skip


def rows(d5, d10, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (31.4347, 0.1389, 1.80518),  # 1
        (4.7676, 0.5278, 1.51633),
        (-4.498, 0.0278, None),
        (2.0589, 0.4028, 1.49171),
        (5.4294, d5, None),  # 5
        (1.9414, 0.0694, 1.834),
        (0.936, 0.2911, None),
        (-1.1284, 0.0694, 1.7725),
        (0.8463, 0.2917, 1.84666),
        (12.2571, d10, None),  # 10
        (INF, d11, None),
        (1.2488, 0.4901, 1.49171),
        (-1.7824, 0.0356, None),
        (-1.4309, 0.0694, 1.84666),
        (-3.5921, 0.0278, None),  # 15
        (-6.4673, 0.4167, 1.51633),
        (-1.4396, 1.2477, None),
        (1.1735, 0.5181, 1.49171),
        (3.401, 0.1755, None),
        (-0.9551, 0.0694, 1.84666),  # 20
        (-1.6966, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5247393A/example-3")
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
