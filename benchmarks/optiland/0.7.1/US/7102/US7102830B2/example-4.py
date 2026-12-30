"""Zoom lens, 7 elements, 4.514 to 12.895 mm, f/2.65 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.84566, 2.30037, 1.42364),
    2: (4.45276, 7.93048, 1.21243),
    3: (1.5, 13.4211, 0.99032),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00076649, 6.5573e-06, -1.8311e-06),
    6: (0.0, -0.0010316, -2.0895e-05, -8.5826e-06),
    13: (0.0, 5.0482e-05, -1.2128e-05, 3.1814e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (142.2438, 0.7, 1.7432),  # 1
        (5.0719, 1.8861, None),
        (8.4186, 1.8, 1.84666),
        (15.1677, d4, None),
        (INF, 1.2, None),  # 5
        (3.6066, 2.0, 1.7432),
        (15.0, 0.6, 1.801),
        (3.0941, 0.5, None),
        (10.1001, 1.3, 1.7725),
        (-7.0, 0.6, 1.84666),  # 10
        (-21.2519, d11, None),
        (19.9825, 1.8, 1.48749),
        (-15.63, d13, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2098, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7102830B2/example-4")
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
