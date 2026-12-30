"""Zoom lens, 3 elements, 36.2 to 67.73 mm, f/5.79 to 10.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (24.83, 5.993048),
    2: (17.92, 21.135626),
    3: (13.95, 37.412528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.01e-05, -9.3e-07, 2.12e-09, -7.43e-11),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (20.9, 1.5, 1.58306),  # 1
        (14.61, 8.45, None),
        (200.48, 3.0, 1.497),
        (-12.61, 1.0, None),
        (INF, d5, None),  # 5
        (-17.77, 1.7, 1.60311),
        (1252.95, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218478A/example-5")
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
