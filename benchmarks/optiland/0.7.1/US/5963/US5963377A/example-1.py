"""Zoom lens, 8 elements, 8.2 to 27 mm, f/4.12 to 8.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d12, d16, d20
    1: (5.831, 3.351, 0.2, 0.584428),
    2: (3.163, 1.809, 7.111, 0.583049),
    3: (0.427, 1.784, 15.172, 0.587122),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00081615, 8.45e-05, -7.7756e-05, 1.3292e-05, -1.2185e-06),
    7: (0.0, 0.001847, -1.0277e-05, -4.7766e-05, 8.244e-06, -8.4956e-07),
    13: (0.0, 0.001245, -0.00017142, 5.854e-05, -6.4512e-06, 3.5323e-07),
}  # fmt: skip


def rows(d4, d12, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-47.224, 0.5, 1.801),  # 1
        (5.757, 0.7, None),
        (6.528, 1.45, 1.8335),
        (14.092, d4, None),
        (INF, 1.308, None),  # 5
        (3.715, 1.25, 1.57885),
        (-63.854, 0.1, None),
        (308.501, 0.981, 1.84666),
        (4.385, 0.435, None),
        (8.637, 1.095, 1.65446),  # 10
        (-7.37, 0.569, None),
        (INF, d12, None),
        (-18.214, 1.0, 1.5834),
        (-6.471, 1.0, None),
        (-3.812, 0.31, 1.78831),  # 15
        (-21.539, d16, None),
        (INF, 4.0, 1.5168),
        (INF, 0.2, None),
        (INF, 0.8, 1.7725),
        (-11.111, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963377A/example-1")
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
