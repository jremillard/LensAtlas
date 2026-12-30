"""Zoom lens, 7 elements, 4.563 to 12.882 mm, f/2.7 to 4.54. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d14
    1: (12.04469, 2.53628, 0.92173),
    2: (4.61703, 7.84153, 0.68996),
    3: (1.5, 12.31026, 1.40164),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00072606, 1.9216e-05, -4.0279e-06),
    6: (0.0, -0.0011754, 2.6952e-06, -4.5961e-06),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (49.3332, 0.7, 1.7432),  # 1
        (4.5702, 1.8365, None),
        (6.6819, 1.8, 1.84666),
        (10.1396, d4, None),
        (INF, 1.2, None),  # 5
        (4.2027, 2.0, 1.8061),
        (25.0, 0.6, 1.84666),
        (3.9717, 0.5, None),
        (11.5202, 1.3, 1.7725),
        (-9.9597, 0.15, None),  # 10
        (8.1954, 0.6, 1.8061),
        (4.9446, d12, None),
        (80.8681, 1.8, 1.48749),
        (-9.1775, d14, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2073, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7102830B2/example-1")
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
