"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.04. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d15, d19
    1: (1.316, 0.154, 0.108, 0.0005572647),
    2: (0.906, 0.338, 0.333, -0.0003985991),
    3: (1.316, 0.146, 0.116, -0.0007864821),
    4: (0.906, 0.326, 0.345, -0.001796819),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.034851, 0.64538, 0.76153, -4.0697, 6.6351, -6.0944, 3.2512, -0.77827),
    2: (0.0, -0.032949, 0.90247, -0.93936, 1.9961, -3.8931, 2.7806, 0.59059, -1.0156),
}  # fmt: skip


def rows(d4, d9, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-5.433, 0.201, 1.5101),  # 1
        (8.778, 0.305, None),
        (INF, 0.071, 1.4875),
        (1.111, d4, None),
        (2.526, 0.188, 1.7995),  # 5
        (-7.472, 0.38, None),
        (INF, 1.216, None),
        (6.831, 0.144, 1.6968),
        (-1.996, d9, None),
        (-1.239, 0.054, 1.8467),  # 10
        (3.651, 0.095, None),
        (-1.537, 0.283, 1.623),
        (-1.321, 0.172, None),
        (10.008, 0.241, 1.6031),
        (-1.754, d15, None),  # 15
        (1.593, 0.228, 1.623),
        (8.939, 0.73, None),
        (INF, 1.206, 1.5163),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8199419B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
