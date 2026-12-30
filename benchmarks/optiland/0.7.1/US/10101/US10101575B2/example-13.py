"""Endoscope objective, 9 elements, 1.11 to 1.4 mm, f/7.62 to 7.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.055  # no value depends on it

POSITIONS = {  # d7, d11, d23
    1: (0.2, 1.9, -0.100672),
    2: (1.8, 0.3, -0.689361),
}


def rows(d7, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.35, 1.883),  # 1
        (1.108, 1.18, None),
        (-2.043, 1.57, 1.72916),
        (-2.391, 0.05, None),
        (5.855, 1.03, 1.7725),  # 5
        (-2.46, 0.34, 1.92286),
        (-4.244, d7, None),
        (INF, 0.03, None),
        (INF, 0.3, 1.7725),
        (1.358, 0.5, 1.5927),  # 10
        (9.321, d11, None),
        (4.364, 1.4, 1.48749),
        (-3.267, 0.05, None),
        (5.198, 1.7, 1.48749),
        (-2.13, 0.24, 1.95906),  # 15
        (-5.691, 0.3, None),
        (INF, 0.03, None),
        (INF, 0.4, 1.523),
        (INF, 0.72, None),
        (INF, 0.75, 1.51633),  # 20
        (INF, 0.01, 1.513),
        (INF, 0.65, 1.5051),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10101575B2/example-13")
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
print(json.dumps(out))
