"""Zoom lens, 12 elements, 5.877 to 61.008 mm, f/2.8 to 3.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d20, d23
    1: (0.6, 22.66, 4.81, 3.89, 6.17, -0.0106987),
    2: (11.88, 10.06, 2.87, 4.56, 7.94, -0.00996913),
    3: (21.67, 2.09, 0.69, 12.26, 1.77, -0.001433081),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.358, -0.000211486, -1.78509e-06, -1.45368e-08),
    19: (-0.651, -6.76701e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d11, d16, d20, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (53.604, 1.42, 1.84666),  # 1
        (27.497, 5.47, 1.6516),
        (554.374, 0.09, None),
        (25.359, 3.19, 1.72916),
        (67.717, d5, None),  # 5
        (38.745, 0.95, 1.816),
        (7.357, 5.51, None),
        (-26.317, 0.73, 1.51742),
        (9.26, 2.74, 1.84666),
        (35.535, d10, None),  # 10
        (INF, d11, None),
        (9.386, 3.37, 1.6935),
        (-42.113, 0.1, None),
        (12.263, 1.8, 1.72342),
        (353.462, 0.77, 1.84666),  # 15
        (6.3, d16, None),
        (-10.184, 0.9, 1.80518),
        (-13.515, 0.1, None),
        (13.351, 2.63, 1.58913),
        (-18.066, d20, None),  # 20
        (INF, 3.5, 1.51633),
        (INF, 1.0, None),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6788474B2/embodiment-4")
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
