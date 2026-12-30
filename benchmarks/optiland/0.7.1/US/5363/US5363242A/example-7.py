"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (0.36, 2.48, 1.04, 1.109668),
    2: (2.65, 0.19, 1.04, 1.113233),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.005854, -0.0008739, 0.0),
    4: (0.0, 0.001689, 0.0006565, 0.0),
    6: (0.0, -0.06789, 0.0, 0.0),
    11: (0.0, -0.01586, 0.01011, -0.01198),
    16: (0.0, -0.007281, 0.004308, -0.03633),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (5.113, 0.1562, 1.78472),  # 1
        (3.075, 0.2139, None),
        (2.318, 1.0905, 1.603),
        (-8.43, d4, None),
        (-23.904, 0.125, 1.883),  # 5
        (0.768, 0.3658, None),
        (-1.376, 0.125, 1.64328),
        (1.119, 0.2917, 1.85026),
        (-2.955, d9, None),
        (INF, 0.2188, None),  # 10
        (4.188, 0.5, 1.58313),
        (-4.392, d12, None),
        (2.446, 0.1458, 1.84666),
        (1.26, 0.0149, None),
        (1.35, 0.875, 1.58313),  # 15
        (-3.104, 0.8333, None),
        (INF, 0.8333, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5363242A/example-7")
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
print(json.dumps(out))
