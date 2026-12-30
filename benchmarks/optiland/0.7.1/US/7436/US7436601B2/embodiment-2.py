"""Zoom lens, 5 elements, 5.952 to 17.097 mm, f/3.26 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (10.8, 8.64),
    2: (4.8, 12.53),
    3: (1.26, 19.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.766, 0.000315109, -1.4525e-07, 6.20761e-09, -1.86943e-09),
    6: (-3.522, 0.00333417, -0.000126709, 9.03084e-06, -3.57915e-07),
    9: (-36.821, 0.00085637, 0.000219507, -7.65093e-06, 2.14774e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (46.387, 1.0, 1.8061),  # 1
        (3.854, 1.77, None),
        (7.382, 1.62, 1.84666),
        (17.384, d4, None),
        (INF, -0.26, None),  # 5
        (4.855, 2.52, 1.58313),
        (37.142, 2.32, 1.84666),
        (6.503, 1.93, 1.51633),
        (-15.584, d9, None),
        (INF, 0.5, 1.54771),  # 10
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.53, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7436601B2/embodiment-2")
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
