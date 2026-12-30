"""Zoom lens, 10 elements, 8.05 to 31.31 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d20
    1: (0.2, 17.08313, 4.388175, 4.437559, 5.062106),
    2: (10.217877, 7.007802, 1.286246, 8.0, 5.728033),
    3: (19.334206, 0.799915, 0.8, 15.0, 4.127322),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 6.4974e-05, -2.8539e-07, 6.008e-10, 0.0),
    6: (0.0, 2.9736e-05, 6.1087e-07, 0.0, 0.0),
    11: (0.001707, -0.000151, 6.6001e-07, -3.3193e-08, 5.1675e-10),
    17: (0.0, -7.6936e-05, 6.5992e-07, -1.0868e-08, 2.7339e-11),
}  # fmt: skip


def rows(d4, d9, d10, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (31.4979, 5.974, 1.4875),  # 1
        (-103.4744, 0.711, None),
        (-67.8529, 1.8, 1.8466),
        (-91.0189, d4, None),
        (-329.6936, 2.5, 1.5855),  # 5
        (8.4989, 5.896, None),
        (-17.8119, 2.4, 1.4875),
        (17.4042, 3.881, 1.8052),
        (-90.9936, d9, None),
        (INF, d10, None),  # 10
        (11.7565, 0.08, 1.52),
        (10.9628, 5.3, 1.5688),
        (-22.75, 0.1, None),
        (11.7696, 3.983, 1.7432),
        (-60.5215, 0.762, 1.8466),  # 15
        (6.6212, d16, None),
        (9.7707, 3.0, 1.5247),
        (84.9241, 0.0, None),
        (INF, 2.0, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7580201B2/embodiment-1")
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
