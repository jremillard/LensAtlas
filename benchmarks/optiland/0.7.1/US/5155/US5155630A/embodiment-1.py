"""Video lens, 8 elements, 10.27 to 29.6 mm, f/1.73 to 1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d16
    1: (16.386, 3.2, 8.316606),
    2: (8.947, 15.31, 8.316183),
    3: (2.0, 19.233, 8.316205),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00012133, -6.6114e-07, -3.108e-08),
    10: (0.0, -0.0001277, -8.8962e-10, -1.6502e-08),
}  # fmt: skip


def rows(d4, d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (26.87, 1.5, 1.84666),  # 1
        (17.513, 1.3, None),
        (19.302, 5.0, 1.713),
        (-198.263, d4, None),
        (-47.619, 1.0, 1.7725),  # 5
        (8.403, 1.9, None),
        (11.995, 2.8, 1.84666),
        (21.251, d8, None),
        (INF, 2.2, None),
        (-36.115, 3.4, 1.7725),  # 10
        (-15.833, 4.6, None),
        (213.858, 2.8, 1.84666),
        (16.582, 4.8, 1.713),
        (-15.312, 5.0, None),
        (INF, 8.6, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155630A/embodiment-1")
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
