"""Zoom lens, 7 elements, 4.51 to 12.89 mm, f/2.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d19
    1: (11.76305, 3.0, 1.682798),
    2: (4.51981, 7.85398, 1.706691),
    3: (2.0, 12.77399, 1.688877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -9.5332e-05, 1.8422e-05, -1.0064e-06, 2.7097e-08),
    8: (0.0, -0.00054658, -2.9677e-08, 4.718e-09, -3.7363e-08),
    14: (0.0, 0.0012499, -6.7022e-05, 2.3537e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (20.3352, 1.0, 1.801),  # 1
        (6.2998, 2.0116, None),
        (300.0, 0.9, 1.6935),
        (8.4921, 0.2, None),
        (7.2576, 1.5641, 1.80518),  # 5
        (22.9955, d6, None),
        (INF, 1.0, None),
        (9.841, 1.3962, 1.58913),
        (-13.6268, 0.3, None),
        (3.6135, 1.7147, 1.6968),  # 10
        (7.6098, 0.5, 1.80518),
        (2.5736, d12, None),
        (-569.509, 1.5368, 1.58913),
        (-7.3307, 0.5, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.0, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515804B2/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
