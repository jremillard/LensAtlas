"""Zoom lens, 7 elements, 5.2 to 19.4 mm, f/3.38 to 3.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (16.8, 3.12, 4.56, 0.751009),
    2: (2.94, 17.24, 3.28, 0.721862),
    3: (1.8, 21.45, 2.69, 0.719375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.77797, 0.00166314, -1.23495e-05, 3.81177e-07, -4.17703e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (41.517, 1.2, 1.68343),  # 1
        (4.534, 2.7, None),
        (7.97, 2.0, 1.84666),
        (12.658, d4, None),
        (INF, 0.7, None),  # 5
        (7.558, 1.95, 1.48749),
        (-34.663, 0.28, None),
        (6.322, 2.05, 1.638539),
        (-7.499, 1.5, 1.834),
        (4.833, 0.83, None),  # 10
        (20.441, 1.5, 1.696797),
        (-21.202, d12, None),
        (46.14, 1.25, 1.834807),
        (-35.618, d14, None),
        (INF, 0.81, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-2")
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
