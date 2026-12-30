"""Zoom lens, 15 elements, 12 to 72 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.6  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.114, 23.638, 7.11, 17.4063),
    2: (16.256, 6.655, 8.95, 17.40641),
    3: (25.591, 5.092, 1.179, 17.40632),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (87.0, 2.0, 1.80518),  # 1
        (41.532, 10.05, 1.58913),
        (-247.078, 0.2, None),
        (35.919, 7.65, 1.58913),
        (151.701, d5, None),  # 5
        (159.128, 0.95, 1.755),
        (15.375, 4.38, None),
        (-26.89, 0.8, 1.6968),
        (19.555, 3.35, 1.80518),
        (5725.713, d10, None),  # 10
        (-20.768, 0.9, 1.58913),
        (-102.415, d12, None),
        (-109.607, 2.85, 1.58913),
        (-27.681, 0.11, None),
        (88.731, 2.4, 1.58913),  # 15
        (-83.49, 4.13, None),
        (21.873, 4.4, 1.5168),
        (-594.145, 0.5, None),
        (49.557, 2.4, 1.5168),
        (131.49, 1.51, None),  # 20
        (-52.639, 1.34, 1.80518),
        (393.691, 11.17, None),
        (244.135, 1.12, 1.80518),
        (19.504, 3.33, None),
        (43.509, 2.8, 1.6968),  # 25
        (-29.494, 0.12, None),
        (16.563, 2.4, 1.6968),
        (30.605, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4699474A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
