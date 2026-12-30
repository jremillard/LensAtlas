"""Zoom lens, 6 elements, 39.1 to 75.89 mm, f/4.66 to 9.04. Optiland 0.7.1.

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
    1: (9.22, 12.019528),
    2: (6.11, 21.539671),
    3: (2.13, 45.192068),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.734e-05, 4.279e-07, 4.256e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (14.64, 2.0, 1.57098),  # 1
        (83.49, 0.94, None),
        (-17.28, 3.25, 1.834),
        (21.9, 0.22, None),
        (40.22, 3.72, 1.51633),  # 5
        (-17.12, 0.15, None),
        (41.07, 2.37, 1.53171),
        (-17.9, 1.2, None),
        (INF, d9, None),
        (-40.66, 2.0, 1.58306),  # 10
        (-29.32, 5.94, None),
        (-10.16, 1.1, 1.69679),
        (-40.83, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798873A/example-3")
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
