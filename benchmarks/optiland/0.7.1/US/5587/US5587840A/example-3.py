"""Zoom lens, 6 elements, 28.95 to 101.55 mm, f/4.95 to 9.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d11, d13
    1: (1.17, 3.16, 12.52, 5.445408),
    2: (6.64, 9.99, 6.4, 22.634282),
    3: (13.21, 17.1, 2.37, 48.278334),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.68018, 1.92606e-06, -1.71236e-07, 8.58958e-09, 0.0),
    12: (-0.882017, 8.80573e-05, -3.69884e-07, -1.35664e-09, 2.50436e-11),
    13: (0.0, 2.4954e-05, -2.20102e-07, 7.40066e-10, 0.0),
}  # fmt: skip


def rows(d4, d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (62.616, 3.8, 1.48749),  # 1
        (-41.448, 0.11, None),
        (-39.448, 1.2, 1.846659),
        (986.523, d4, None),
        (15.665, 2.5, 1.784723),  # 5
        (24.51, d6, None),
        (INF, 2.1, None),
        (-10.437, 1.0, 1.846659),
        (-14.514, 0.85, None),
        (44.541, 5.0, 1.583126),  # 10
        (-12.942, d11, None),
        (-9.722, 1.5, 1.743198),
        (-47.447, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-3")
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
