"""Zoom lens, 11 elements, 37.2 to 25.4 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d21, d23
    1: (2.0, 12.469, 9.619, 0.000317),
    2: (35.947, 7.251, 6.749, 0.000458),
    3: (80.115, 3.0, 4.289, 0.000408),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -8.4195e-06, -4.1243e-09, 4.4601e-12, -1.6665e-14),
    19: (0.0, 3.698e-06, 3.7995e-09, -4.7802e-12, 7.5169e-15),
}  # fmt: skip


def rows(d6, d11, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-166.591, 4.0, 1.62041),  # 1
        (28.156, 8.0, None),
        (76.966, 3.0, 1.493),
        (44.632, 16.0, None),
        (161.635, 7.5, 1.60311),  # 5
        (-73.69, d6, None),
        (366.056, 3.2, 1.80518),
        (75.337, 7.0, 1.713),
        (-102.345, 0.3, None),
        (110.516, 4.5, 1.6968),  # 10
        (211.819, d11, None),
        (INF, 2.0, None),
        (-54.292, 3.0, 1.7725),
        (62.156, 6.5, 1.80741),
        (-70.275, 38.0, None),  # 15
        (-178.28, 3.5, 1.84666),
        (58.354, 3.8, None),
        (99.748, 7.5, 1.493),
        (-73.718, 0.3, None),
        (96.26, 14.0, 1.4931),  # 20
        (-37.998, d21, None),
        (INF, 73.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014267A/embodiment-5")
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
