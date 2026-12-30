"""Zoom lens, 7 elements, 7.73 to 19.64 mm, f/2.75 to 4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d6, d7, d13, d20
    1: (0.763, 9.097, 5.427, 0.5, 0.999861),
    2: (5.618, 4.241, 3.496, 2.432, 0.999748),
    3: (9.06, 0.8, 0.7, 5.227, 0.999789),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00065095, -1.6721e-05, -1.1123e-06),
    12: (0.0, -0.00094384, -0.00010989, 0.0),
}  # fmt: skip


def rows(d4, d6, d7, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (12.7093, 0.9, 1.84666),  # 1
        (12.9208, 0.9036, None),
        (201.1721, 1.7955, 1.6968),
        (-39.5354, d4, None),
        (-22.8157, 0.7913, 1.618),  # 5
        (15.5874, d6, None),
        (INF, d7, None),
        (5.1543, 2.5022, 1.6935),
        (-22.3031, 0.9119, None),
        (32.2246, 0.7024, 1.84666),  # 10
        (4.1669, 0.6233, None),
        (4.5536, 1.4312, 1.6935),
        (5.234, d13, None),
        (8.9826, 1.7462, 1.69895),
        (369.4686, 0.4813, None),  # 15
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),
        (INF, 0.45, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260834A/example-4")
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
