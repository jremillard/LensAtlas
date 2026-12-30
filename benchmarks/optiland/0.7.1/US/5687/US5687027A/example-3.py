"""Zoom lens, 7 elements, 39.2 to 111.5 mm, f/3.6 to 10.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14
    1: (11.69, 11.67221),
    2: (8.33, 21.56318),
    3: (1.85, 75.89643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.777e-05, 3.386e-07, 2.875e-09, 0.0),
    10: (0.0, 7.221e-05, 3.289e-07, 1.267e-09, 1.935e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (28.45, 1.8, 1.64768),  # 1
        (63.65, 1.09, None),
        (-23.68, 1.5, 1.84665),
        (-55.69, 3.98, None),
        (-104.45, 2.0, 1.48749),  # 5
        (-22.27, 0.1, None),
        (-97.7, 3.0, 1.48749),
        (-15.01, 0.5, None),
        (INF, d9, None),
        (-44.13, 0.05, 1.52421),  # 10
        (-110.0, 2.83, 1.68893),
        (-24.34, 3.75, None),
        (-10.73, 1.3, 1.804),
        (-61.58, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687027A/example-3")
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
