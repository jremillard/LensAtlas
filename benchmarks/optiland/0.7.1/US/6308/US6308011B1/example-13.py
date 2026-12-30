"""Zoom lens, 8 elements, 1 to 2.48 mm, f/2.83 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d18
    1: (3.13, 0.99, 0.3143481),
    2: (1.04, 2.13, 0.5339022),
    3: (0.52, 2.89, 0.6853767),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0165225, -0.00240186, 0.00119204),
    16: (0.0, 0.0148893, 0.000263343, -0.00689762),
}  # fmt: skip


def rows(d6, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (3.6628, 0.1739, 1.7433),  # 1
        (1.7259, 0.5837, None),
        (26.0395, 0.149, 1.6968),
        (1.546, 0.3229, None),
        (2.0099, 0.4223, 1.84666),  # 5
        (4.0564, d6, None),
        (INF, 0.0994, None),
        (1.0506, 0.4223, 1.834),
        (-21.937, 0.0472, None),
        (-2.9576, 0.1242, 1.76182),  # 10
        (0.9251, 0.1292, None),
        (2.6706, 0.3477, 1.6968),
        (-2.5424, d13, None),
        (2.5056, 0.1242, 1.834),
        (1.6368, 0.5216, 1.58313),  # 15
        (-15.3074, 0.2484, None),
        (INF, 0.8694, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6308011B1/example-13")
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
