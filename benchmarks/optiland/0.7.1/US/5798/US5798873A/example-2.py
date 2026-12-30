"""Zoom lens, 6 elements, 39.1 to 77.77 mm, f/4.66 to 9.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.5, 11.615217),
    2: (6.05, 22.245056),
    3: (2.13, 46.277033),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.815e-05, 4.717e-07, 3.099e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (14.77, 2.0, 1.56383),  # 1
        (83.38, 0.95, None),
        (-16.68, 3.36, 1.80609),
        (21.7, 0.19, None),
        (35.11, 3.41, 1.48749),  # 5
        (-16.07, 0.15, None),
        (44.17, 2.32, 1.53171),
        (-17.97, 1.2, None),
        (INF, d9, None),
        (-39.95, 2.0, 1.58306),  # 10
        (-29.96, 6.02, None),
        (-10.15, 1.1, 1.69679),
        (-38.43, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798873A/example-2")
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
