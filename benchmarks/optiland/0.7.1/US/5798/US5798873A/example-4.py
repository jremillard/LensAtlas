"""Zoom lens, 6 elements, 39.1 to 74.49 mm, f/4.66 to 8.88. Optiland 0.7.1.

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
    1: (9.04, 11.968121),
    2: (6.82, 18.38489),
    3: (2.13, 44.200703),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.247e-05, 4.969e-07, 3.2e-09),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (14.76, 2.0, 1.58267),  # 1
        (79.15, 0.93, None),
        (-16.47, 3.26, 1.834),
        (21.87, 0.2, None),
        (35.94, 3.04, 1.48749),  # 5
        (-15.74, 0.15, None),
        (41.29, 2.44, 1.54072),
        (-17.31, 1.2, None),
        (INF, d9, None),
        (-37.3, 2.0, 1.58306),  # 10
        (-30.76, 6.02, None),
        (-9.26, 1.1, 1.60311),
        (-36.12, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798873A/example-4")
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
