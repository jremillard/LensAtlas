"""Zoom lens, 11 elements, 82.8 to 193.03 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17, d21
    1: (1.73, 23.04, 0.44, 19.95, 39.839213),
    2: (28.9, 12.99, 9.72, 10.67, 49.125799),
    3: (43.16, 4.7, 19.59, 0.8, 58.968401),
}


def rows(d4, d8, d11, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (55.55, 1.8, 1.80518),  # 1
        (39.55, 0.44, None),
        (43.11, 5.0, 1.6516),
        (-885.45, d4, None),
        (-58.48, 1.0, 1.801),  # 5
        (23.07, 1.0, None),
        (25.36, 2.9, 1.84666),
        (429.18, d8, None),
        (-132.23, 1.0, 1.84666),
        (74.5, 4.3, 1.51118),  # 10
        (-26.97, d11, None),
        (36.82, 3.3, 1.54814),
        (-107.9, 1.4, None),
        (-30.82, 1.0, 1.84666),
        (-47.37, 0.15, None),  # 15
        (-66.99, 2.5, 1.51118),
        (-35.35, d17, None),
        (-129.57, 2.4, 1.80518),
        (-32.59, 1.0, None),
        (-30.77, 1.0, 1.7725),  # 20
        (38.87, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042927A/example-8")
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
