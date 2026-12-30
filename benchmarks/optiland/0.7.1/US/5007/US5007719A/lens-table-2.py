"""Zoom lens, 6 elements, 18.375 to 28.36 mm, f/3.45 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (1.1, 0.646, 3.694, 3.983),
    2: (0.76, 4.18, 0.5, 3.983),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, 3.3703e-05, 5.15e-07),
    20: (0.0, 2.4884e-05, 3.8686e-08),
}  # fmt: skip


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.3, None),  # 1
        (INF, 1.0, 1.51633),
        (INF, 3.5, None),
        (INF, 1.0, 1.51633),
        (INF, 3.2, None),  # 5
        (INF, 9.0, 1.79952),
        (INF, d7, None),
        (11.6553, 3.07, 1.51633),
        (39.8394, d9, None),
        (INF, 7.7843, 1.54869),  # 10
        (INF, 1.2, None),
        (-9.2241, 0.8, 1.883),
        (40.0065, d13, None),
        (INF, 1.7972, 1.72916),
        (-12.4589, 0.2, None),  # 15
        (849.8133, 2.5, 1.72916),
        (-33.9956, 0.2, None),
        (11.3343, 2.9503, 1.72916),
        (INF, 0.97, 1.84666),
        (19.918, 1.87, None),  # 20
        (INF, 10.5, 1.54869),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5007719A/lens-table-2")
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
