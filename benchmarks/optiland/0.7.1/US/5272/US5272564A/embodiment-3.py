"""Zoom lens, 13 elements, 135 to 405 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23
    1: (4.219, 57.577, 40.202, 88.444306),
    2: (65.516, 33.792, 2.69, 88.440591),
    3: (85.949, 10.006, 6.044, 88.435454),
}


def rows(d7, d12, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (148.0, 10.0, 1.49782),  # 1
        (-1118.658, 22.063, None),
        (119.0, 4.0, 1.80411),
        (78.644, 10.0, 1.49782),
        (1063.839, 9.369, None),  # 5
        (-1100.0, 4.0, 1.7495),
        (400.802, d7, None),
        (-1000.0, 3.38, 1.67003),
        (61.167, 8.0, None),
        (-68.0, 3.38, 1.6935),  # 10
        (79.0, 4.72, 1.86074),
        (-548.723, d12, None),
        (187.0, 6.0, 1.5186),
        (-47.0, 3.78, 1.80384),
        (-81.324, d15, None),  # 15
        (64.7, 6.75, 1.49782),
        (-555.0, 11.0, None),
        (-600.0, 4.05, 1.7552),
        (343.422, 55.35, None),
        (165.375, 5.4, 1.60717),  # 20
        (-659.505, 5.8, None),
        (-44.5, 4.05, 1.48749),
        (-95.754, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272564A/embodiment-3")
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
