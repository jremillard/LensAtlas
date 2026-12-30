"""Zoom lens, 13 elements, 4.4 to 22 mm, f/2.85 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d13, d25, d29
    1: (0.5, 33.49, 4.85, 0.001692),
    2: (8.59, 13.35, 9.82, -0.002005),
    3: (19.44, 3.5, 17.24, 0.003432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-7.7844, 3.28e-05, 5.8796e-07, -3.23e-08, 3.9422e-10),
}  # fmt: skip


def rows(d5, d13, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (58.927, 1.0, 1.80518),  # 1
        (37.067, 3.0, 1.6968),
        (161.173, 0.2, None),
        (34.082, 1.8, 1.60311),
        (63.182, d5, None),  # 5
        (21.883, 0.6, 1.7725),
        (7.635, 3.2, None),
        (45.221, 0.6, 1.713),
        (11.099, 2.0, None),
        (-87.468, 0.6, 1.713),  # 10
        (27.653, 1.5, None),
        (16.558, 2.0, 1.84666),
        (72.202, d13, None),
        (INF, 0.0, None),
        (15.448, 2.5, 1.6935),  # 15
        (-34.64, 0.2, None),
        (12.383, 3.5, 1.6968),
        (-13.565, 0.6, 1.834),
        (12.28, 1.5, None),
        (30.7, 1.0, 1.80518),  # 20
        (11.175, 1.0, None),
        (64.039, 2.0, 1.48749),
        (-13.726, 3.5, None),
        (23.153, 1.8, 1.48749),
        (-67.425, d25, None),  # 25
        (INF, 1.75, 1.5488),
        (INF, 0.2, None),
        (INF, 1.75, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867925B1/example-2")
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
