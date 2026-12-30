"""Zoom lens for a small sensor, 9 elements, 1 to 2.83737 mm, f/2.07 to 3.32. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16, d20
    1: (2.64248, 0.31278, 0.306),
    2: (1.54004, 0.89799, 0.306),
    3: (0.36408, 2.6692, 0.306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.201885, -0.575443, 1.44367, -1.43251),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (3.3344, 0.1578, 1.804),  # 1
        (1.199, 0.3398, None),
        (-3.8574, 0.1335, 1.6779),
        (2.5779, 0.085, None),
        (2.1254, 0.3155, 1.84666),  # 5
        (11.1743, d6, None),
        (INF, 0.1214, None),
        (3.1547, 0.3155, 1.804),
        (-6.3777, 0.0243, None),
        (1.7098, 0.4794, 1.6393),  # 10
        (-2.065, 0.8495, 1.7847),
        (1.1352, 0.1153, None),
        (3.6297, 0.2366, 1.48749),
        (-111.3138, 0.4794, None),
        (2.4154, 0.2609, 1.804),  # 15
        (20.2529, d16, None),
        (14.4541, 0.3034, 1.60602),
        (-4.2949, 0.1214, None),
        (INF, 0.4053, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6304389B1/embodiment-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
