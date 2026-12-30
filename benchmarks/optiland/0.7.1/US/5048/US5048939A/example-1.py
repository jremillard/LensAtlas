"""Zoom lens, 11 elements, 9 to 49.6 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d10, d12, d23
    1: (0.54, 16.2, 4.98, 1.460702),
    2: (15.42, 1.92, 4.38, 1.461396),
    3: (18.24, 2.52, 0.95, 1.47089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.2439, -6.699e-05, 1.5041e-08, 1.9326e-09, -1.8537e-11),
    21: (-79.747, 2.9723e-05, -6.0889e-08, -1.7263e-09, 1.1177e-10),
}  # fmt: skip


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (53.6, 0.9, 1.8467),  # 1
        (28.92, 6.5, 1.5891),
        (-97.39, 0.2, None),
        (24.91, 3.2, 1.5891),
        (54.74, d5, None),  # 5
        (23.4, 0.85, 1.7432),
        (9.91, 3.41, None),
        (-15.28, 0.85, 1.7432),
        (10.79, 2.72, 1.8467),
        (353.0, d10, None),  # 10
        (-16.06, 0.85, 1.7234),
        (-71.54, d12, None),
        (15.43, 3.7, 1.5891),
        (-78.11, 0.84, None),
        (INF, 3.2, None),  # 15
        (16.31, 4.0, 1.713),
        (-71.84, 0.3, None),
        (35.6, 0.85, 1.8052),
        (9.289, 1.3, None),
        (12.53, 3.4, 1.5891),  # 20
        (-55.83, 11.0, None),
        (INF, 5.78, 1.5231),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048939A/example-1")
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
