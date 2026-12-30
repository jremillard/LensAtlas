"""Zoom lens, 10 elements, 28.8 to 77.01 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20
    1: (39.81, 2.34, 17.95, 41.297598),
    2: (11.56, 10.34, 9.95, 49.30565),
    3: (1.01, 18.34, 1.95, 57.318735),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 4.54988e-06, 3.91367e-09, 1.11697e-10, -6.30557e-13),
}  # fmt: skip


def rows(d6, d12, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (69.29, 1.8, 1.7725),  # 1
        (26.715, 6.9, None),
        (3674.837, 1.6, 1.7725),
        (37.386, 0.1, None),
        (31.958, 3.9, 1.80518),  # 5
        (69.851, d6, None),
        (62.034, 1.5, 1.84666),
        (25.952, 0.07, None),
        (26.641, 4.0, 1.6968),
        (-110.081, 0.1, None),  # 10
        (31.365, 3.15, 1.6968),
        (-395.214, d12, None),
        (INF, 1.75, None),
        (-55.195, 2.1, 1.80518),
        (-25.214, 1.3, 1.60311),  # 15
        (38.462, d16, None),
        (78.946, 1.3, 1.80518),
        (26.654, 0.42, None),
        (29.35, 5.0, 1.58313),
        (-44.797, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-2")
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
