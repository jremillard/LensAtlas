"""Video lens, 10 elements, 1 to 5.7 mm, f/1.85 to 2.62. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d19
    1: (0.13, 1.89, 0.84, 0.554699),
    2: (1.18, 0.84, 0.37, 1.025008),
    3: (1.79, 0.23, 0.84, 0.5520597),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.04927, -0.0043994, -0.0074853),
    17: (0.0, -0.0047561, 0.0067827, -0.11136),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (8.4131, 0.1414, 1.80518),  # 1
        (2.71, 0.5824, 1.60311),
        (-15.678, 0.0333, None),
        (2.4161, 0.3577, 1.804),
        (8.0393, d5, None),  # 5
        (9.604, 0.0832, 1.883),
        (0.7999, 0.3796, None),
        (-1.2229, 0.0832, 1.51742),
        (1.2229, 0.2829, 1.84666),
        (-232.4816, d10, None),  # 10
        (INF, 0.2, None),
        (1.692, 0.4825, 1.58313),
        (-8.8137, d13, None),
        (2.6582, 0.0832, 1.84666),
        (1.0999, 0.0408, None),  # 15
        (1.2824, 0.624, 1.58313),
        (-2.165, 0.8319, None),
        (INF, 1.0815, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5138492A/numerical-example-1")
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
