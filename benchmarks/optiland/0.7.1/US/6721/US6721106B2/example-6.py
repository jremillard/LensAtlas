"""Zoom lens, 7 elements, 3 to 8.6 mm, f/2.3 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d6, d11, d15
    1: (2.654, 9.631, 2.573, 1.200894),
    2: (5.66, 2.374, 6.824, 1.201647),
    3: (2.654, 1.0, 11.205, 1.201721),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00022743, 8.1018e-05, -1.1992e-05),
    4: (0.0, -0.0034914, -0.00012871, -9.9555e-06),
    11: (0.0, 0.0047689, 0.00018896, 7.752e-05),
    13: (0.0, 0.0026471, -5.1516e-05, 1.8942e-06),
}  # fmt: skip


def rows(d2, d6, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.376, 0.75, 1.7545),  # 1
        (5.908, d2, None),
        (-38.428, 0.75, 1.5251),
        (3.454, 1.298, None),
        (6.786, 2.177, 1.5834),  # 5
        (-250.47, d6, None),
        (INF, 0.6, None),
        (4.468, 4.23, 1.76822),
        (-5.283, 0.01, 1.514),
        (-5.283, 0.75, 1.84666),  # 10
        (12.622, d11, None),
        (-17.607, 1.478, 1.5251),
        (-5.316, 0.5, None),
        (INF, 3.4, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721106B2/example-6")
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
