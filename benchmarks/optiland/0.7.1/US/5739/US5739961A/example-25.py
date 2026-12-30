"""Zoom lens, 9 elements, 1 to 12.2 mm, f/1.85 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d21
    1: (0.17, 4.65, 2.15, 0.946087),
    2: (3.35, 0.64, 1.23, 2.712728),
    3: (4.71, 0.25, 1.92, 1.045783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.1333, -0.007726, -0.000319, -0.000247, 0.0001405),
    19: (1.762e-08, -3.68e-06, -1.308e-07, -4.692e-07, 8.387e-05),
}  # fmt: skip


def rows(d6, d12, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (28.993, 0.259, 1.84666),  # 1
        (6.263, 0.245, None),
        (9.462, 0.779, 1.72),
        (-28.794, 0.045, None),
        (4.791, 0.814, 1.72),  # 5
        (57.116, d6, None),
        (8.194, 0.172, 1.7725),
        (1.532, 0.657, None),
        (-3.511, 0.151, 1.72),
        (1.877, 0.215, None),  # 10
        (2.369, 0.518, 1.84666),
        (11.91, d12, None),
        (INF, 0.323, None),
        (5.385, 0.755, 1.58313),
        (-4.934, d15, None),  # 15
        (3.061, 0.172, 1.84666),
        (1.655, 0.043, None),
        (1.71, 0.82, 1.48749),
        (-3.154, 1.079, None),
        (INF, 1.079, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-25")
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
