"""Zoom lens, 6 elements, 39.214 to 114.265 mm, f/4.76 to 11.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (11.19, 10.25),
    2: (4.91, 35.18),
    3: (1.55, 74.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (8.723, 9.14303e-05, 5.13349e-07, 1.20666e-08, -3.54748e-10, 3.432e-14),
    9: (-7.567, 6.41926e-05, 7.80941e-07, -9.78766e-10, 1.16969e-10, 0.0),
    10: (0.0, -3.36938e-05, 6.53076e-07, -2.1619e-08, 3.17099e-10, 0.0),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 1.45, 1.6935),  # 1
        (93.984, 3.72, None),
        (186.818, 1.7, 1.68893),
        (21.234, 7.63, 1.61272),
        (-14.28, 1.0, None),  # 5
        (INF, d6, None),
        (573.34, 1.7, 1.618),
        (40.656, 0.5, None),
        (72.595, 4.05, 1.54072),
        (-35.555, 4.09, None),  # 10
        (-9.472, 1.52, 1.6968),
        (-39.458, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-8")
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
