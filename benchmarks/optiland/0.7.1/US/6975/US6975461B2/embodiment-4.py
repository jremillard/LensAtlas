"""Zoom lens, 9 elements, 8 to 38 mm, f/2.8 to 5.1. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d16, d18, d22
    1: (0.6, 23.6, 7.99, 2.19, 0.79004),
    2: (8.42, 11.42, 13.18, 2.07, 0.791193),
    3: (11.7, 1.94, 22.82, 2.91, 0.793254),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.00013564, -5.1381e-07, -2.3738e-09),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (25.892, 1.0, 1.84666),  # 1
        (18.261, 3.56, 1.6968),
        (-13736.76, d3, None),
        (118.738, 0.9, 1.83481),
        (8.156, 3.22, None),  # 5
        (-17.371, 0.8, 1.7725),
        (83.152, 0.87, None),
        (23.245, 2.4, 1.78472),
        (-45.905, d9, None),
        (INF, 0.97, None),  # 10
        (16.092, 2.65, 1.58913),
        (-41.127, 0.1, None),
        (9.34, 3.47, 1.48749),
        (-49.448, 0.1, None),
        (16.243, 2.5, 1.84666),  # 15
        (5.445, d16, None),
        (24.474, 3.2, 1.58913),
        (-46.889, d18, None),
        (INF, 1.6, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6975461B2/embodiment-4")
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
