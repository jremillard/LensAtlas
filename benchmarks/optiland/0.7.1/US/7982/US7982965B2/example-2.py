"""Zoom lens, 9 elements, 10.25 to 29.3 mm, f/3.57 to 5.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d16, d18
    1: (27.5704, 13.4226, 5.400111),
    2: (11.2409, 20.9643, 5.400143),
    3: (1.5175, 33.8011, 5.400257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.4287, -3.5184e-06, -2.7293e-08, 0.0, 0.0),
    2: (-1.1452, 0.00014798, 3.7193e-07, 1.9371e-09, 2.4306e-12),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (28.6241, 2.3, 1.85135),  # 1
        (8.7, 5.5, None),
        (350.5666, 1.0, 1.744),
        (26.2601, 1.2515, None),
        (19.1923, 4.0078, 1.84666),  # 5
        (81.1513, d6, None),
        (28.5021, 2.0, 1.83481),
        (10.2213, 2.5, 1.618),
        (-39.1851, 2.1349, None),
        (INF, 0.5, None),  # 10
        (11.3103, 3.7408, 1.741),
        (19.5341, 1.0, 1.66755),
        (11.656, 2.1116, None),
        (70.0187, 2.0295, 1.883),
        (9.0005, 2.8, 1.603),  # 15
        (-18.3602, d16, None),
        (INF, 3.07, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7982965B2/example-2")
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
