"""Zoom lens, 10 elements, 1 to 7.65 mm, f/1.47 to 2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (0.18, 2.29, 1.06, 0.9322717),
    2: (1.46, 1.0, 0.52, 1.486017),
    3: (2.22, 0.25, 1.15, 0.8476463),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.312812, -0.0157777, 0.00730546, -0.292454),
    12: (-0.0566843, -0.0287006, 0.00528101, -0.00168777),
}  # fmt: skip


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (6.679, 0.156, 1.80518),  # 1
        (2.978, 0.782, 1.60311),
        (-23.827, 0.023, None),
        (2.513, 0.469, 1.6485),
        (7.028, d5, None),  # 5
        (3.338, 0.078, 1.883),
        (0.867, 0.504, None),
        (-1.068, 0.078, 1.65844),
        (1.438, 0.297, 1.84666),
        (-6.072, d10, None),  # 10
        (INF, 0.2191, None),
        (2.765, 0.579, 1.58913),
        (-4.644, d13, None),
        (7.115, 0.093, 1.84666),
        (1.908, 0.657, 1.48749),  # 15
        (-3.431, 0.023, None),
        (3.301, 0.359, 1.48749),
        (-6.719, 0.782, None),
        (INF, 0.79, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5612825A/example-5")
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
