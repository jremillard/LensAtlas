"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d17
    1: (1.02, 0.088, -0.008182649),
    2: (0.885, 0.178, -0.008822164),
    3: (0.804, 0.237, -0.008863918),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (7.89661, -0.297029, 2.09319, -2.58938, 0.869, 0.617035, 1.14251, -1.49546, 0.506644, -4.39767, 4.32737, 14.5235, -39.6647, 39.2619, -14.2811),
    2: (6.14787, -0.278596, 1.84297, -0.803066, -4.7, 6.83226, 2.7251, -5.232, -7.68876, 11.5277, -17.9045, 37.8223, -52.3687, 62.8225, -36.518),
    9: (0.0, 0.0, -0.0027282, 0.0, -0.00687469, 0.0, -0.0168442, 0.0, -0.127585, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, 0.0519166, 0.0, 0.0306908, 0.0, -0.0621477, 0.0, -0.0803048, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-2.824, 0.21, 1.491),  # 1
        (-2.794, 0.239, None),
        (-2.385, 0.084, 1.4875),
        (0.896, d4, None),
        (INF, 0.315, None),  # 5
        (4.834, 0.159, 1.7725),
        (-3.249, 1.399, None),
        (INF, 0.157, None),
        (11.304, 0.299, 1.5686),
        (-1.387, d10, None),  # 10
        (-1.651, 0.066, 1.7552),
        (3.689, 0.315, 1.5638),
        (-1.975, 0.334, None),
        (2.238, 0.221, 1.6031),
        (380.754, 0.666, None),  # 15
        (INF, 1.363, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-3")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
