"""Zoom lens, 13 elements, 1 to 22.521 mm, f/2.88 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d17, d20, d23, d25
    1: (0.14, 7.982, 0.299, 2.474, 1.087, 0.222804),
    2: (5.904, 1.856, 2.256, 1.144, 2.417, 0.223397),
    3: (7.993, 0.69, 3.039, 0.979, 2.582, 0.224674),
    4: (9.144, 0.298, 3.43, 2.46, 1.101, 0.230319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -0.0334259, 0.0, 0.0, 0.0),
    17: (0.1078, 0.0184724, 0.0212785, 0.0103078, 0.0117476),
    21: (0.0, -0.00192126, 0.00426335, -0.00445547, 0.00170572),
}  # fmt: skip


def rows(d5, d12, d17, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (12.358, 0.261, 1.90366),  # 1
        (8.01, 0.871, 1.497),
        (-95.889, 0.037, None),
        (7.745, 0.667, 1.497),
        (30.201, d5, None),  # 5
        (9.103, 0.131, 1.883),
        (1.632, 0.928, None),
        (-5.585, 0.112, 1.834),
        (6.36, 0.06, None),
        (3.545, 0.653, 1.92286),  # 10
        (-20.985, 0.112, 1.72),
        (15.842, d12, None),
        (INF, 0.485, None),
        (1.561, 0.653, 1.497),
        (-8.973, 0.296, None),  # 15
        (8.067, 0.186, 1.68893),
        (2.797, d17, None),
        (5.593, 0.284, 1.48749),
        (-3.185, 0.112, 1.51742),
        (3.325, d20, None),  # 20
        (3.552, 0.43, 1.883),
        (-4.402, 0.103, 1.92286),
        (-78.128, d23, None),
        (INF, 0.267, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692870B2/example-5")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
