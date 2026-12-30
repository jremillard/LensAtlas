"""Zoom lens, 8 elements, 36.2 to 80 mm, f/3.4 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.6, 10.458, 8.943879),
    2: (7.552, 4.86, 22.24067),
    3: (9.657, 1.111, 40.98886),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.2886, 6.451e-05, -2.403e-07, 1.7881e-10),
    2: (-6.0772, 0.00010444, -1.845e-07, -2.977e-10),
    4: (0.0166, 8.9692e-06, -1.5999e-07, 1.0687e-09),
    5: (2.8252, -8.4426e-05, -1.007e-07, 6.4741e-09),
    6: (-0.00315, 7.4706e-06, 4.1784e-08, -9.0999e-10),
    8: (5.1576, 7.9349e-05, 3.624e-07, 2.9227e-08),
    10: (-1.71563, 1.0486e-05, -7.2196e-08, -1.7747e-09),
    14: (0.0058, 2.7663e-05, -3.3503e-08, 3.8316e-10),
    16: (-0.42389, -1.3266e-05, 1.135e-07, -1.6295e-10),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (70.023, 1.5, 1.76182),  # 1
        (29.931, 1.0, None),
        (14.704, 3.2, 1.5168),
        (279.547, d4, None),
        (-62.178, 1.093, 1.801),  # 5
        (18.343, 1.539, None),
        (47.775, 3.492, 1.71736),
        (-19.674, 3.795, None),
        (54.208, 1.695, 1.7985),
        (18.677, 1.492, None),  # 10
        (35.44, 3.974, 1.51728),
        (-13.567, 0.0, None),
        (INF, d13, None),
        (-19.591, 2.699, 1.70055),
        (-16.804, 3.418, None),  # 15
        (-12.269, 1.799, 1.67),
        (-180.023, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424870A/embodiment-8")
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
