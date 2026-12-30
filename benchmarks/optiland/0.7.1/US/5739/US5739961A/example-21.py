"""Zoom lens, 11 elements, 1 to 12.38 mm, f/1.85 to 2.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 4.42, 2.1, 1.010573),
    2: (2.9, 1.38, 1.31, 2.106758),
    3: (4.72, 0.25, 1.8, 0.934866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-5.554e-08, -1.037e-05, -1.381e-07, -2.999e-07, 4.809e-06),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (15.352, 0.259, 1.84666),  # 1
        (6.053, 0.276, None),
        (9.175, 0.822, 1.6968),
        (-64.975, 0.044, None),
        (4.788, 0.952, 1.6968),  # 5
        (51.54, d6, None),
        (14.746, 0.173, 1.7725),
        (1.398, 0.627, None),
        (-4.127, 0.151, 1.72),
        (1.98, 0.173, None),  # 10
        (2.291, 0.476, 1.84666),
        (14.349, d12, None),
        (INF, 0.324, None),
        (6.744, 0.649, 1.58313),
        (-3.015, 0.111, None),  # 15
        (-2.237, 0.216, 1.60342),
        (-3.434, d17, None),
        (3.143, 0.173, 1.84666),
        (1.751, 0.736, 1.51633),
        (-6.323, 0.043, None),  # 20
        (50.546, 0.411, 1.48749),
        (-6.75, 1.082, None),
        (INF, 1.082, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-21")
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
