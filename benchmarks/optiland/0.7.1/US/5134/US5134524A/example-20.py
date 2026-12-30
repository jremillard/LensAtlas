"""Zoom lens, 7 elements, 1 to 5.56 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (0.23, 1.82, 1.34, 0.955516),
    2: (1.97, 0.76, 1.05, 1.254488),
    3: (2.99, 0.14, 1.39, 0.910835),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.004286, -0.0008227, -0.0002982),
    4: (0.0, 0.003938, -0.000649, -2.587e-05),
    6: (0.0, -0.4106, 0.1751, -2.091),
    10: (0.0, -0.04226, -0.0002742, -0.00609),
    15: (0.0, 0.02237, -0.01619, -0.02158),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (6.665, 0.139, 1.78472),  # 1
        (3.037, 0.107, None),
        (2.355, 0.731, 1.62299),
        (-7.748, d4, None),
        (-2.509, 0.086, 1.7432),  # 5
        (0.735, 0.312, None),
        (1.715, 0.247, 1.84666),
        (4.756, d8, None),
        (INF, 0.1, None),
        (2.094, 0.301, 1.51633),  # 10
        (-5.088, d11, None),
        (2.314, 0.086, 1.84666),
        (1.123, 0.016, None),
        (1.176, 0.462, 1.60311),
        (-2.394, 0.537, None),  # 15
        (INF, 0.645, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-20")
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
