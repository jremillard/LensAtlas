"""Viewfinder, 7 elements, angular magnification 0.374 to 1.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (26.39, 21.93),
    2: (14.32, 56.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.0006759, -6.681e-06, 4.457e-07, 0.0),
    5: (0.0, -0.0005329, -2.221e-06, 3.156e-08, -3.267e-09),
    13: (0.0, -0.0001451, 1.163e-05, -5.892e-07, 1.013e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (12.63, 6.0, 1.49171),  # 1
        (-6.5, 13.0, None),
        (10.58, 4.0, 1.49171),
        (99.6, d4, None),
        (7.27, 5.0, 1.49171),  # 5
        (-13.28, 2.47, None),
        (-105.28, 2.0, 1.80518),
        (6.46, 3.36, None),
        (19.62, 4.0, 1.49171),
        (-13.54, d10, None),  # 10
        (18.93, 3.0, 1.49171),
        (INF, 28.8, None),
        (30.0, 3.5, 1.49171),
        (-32.15, 16.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055868A/example-7")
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
print(json.dumps(out))
