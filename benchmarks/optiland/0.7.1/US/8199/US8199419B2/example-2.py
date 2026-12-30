"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.05. Optiland 0.7.1.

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
    1: (1.189, 0.143, 0.317, 0.0009200864),
    2: (0.789, 0.318, 0.541, -7.59476e-05),
    3: (1.189, 0.136, 0.324, -0.0006366349),
    4: (0.789, 0.307, 0.552, -0.00151826),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.018239, 0.59695, 0.78747, -4.0391, 6.6193, -6.1302, 3.3004, -0.79733),
    2: (0.0, -0.012482, 0.83537, -0.88164, 2.0056, -3.9483, 2.8044, 0.68738, -1.0992),
}  # fmt: skip


def rows(d4, d9, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-5.433, 0.201, 1.5101),  # 1
        (8.674, 0.309, None),
        (-46.857, 0.071, 1.5163),
        (1.132, d4, None),
        (2.771, 0.192, 1.834),  # 5
        (-6.716, 0.489, None),
        (INF, 1.052, None),
        (5.107, 0.174, 1.713),
        (-2.001, d9, None),
        (-1.299, 0.054, 1.8467),  # 10
        (3.009, 0.087, None),
        (-1.526, 0.278, 1.623),
        (-1.307, 0.249, None),
        (8.535, 0.235, 1.6031),
        (-1.752, d15, None),  # 15
        (1.607, 0.223, 1.6031),
        (9.285, 0.685, None),
        (INF, 1.206, 1.5163),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8199419B2/example-2")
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
