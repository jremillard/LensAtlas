"""Zoom lens, 7 elements, 100 to 150 mm, f/4.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d14
    1: (3.54, 3.2, 59.015094),
    2: (13.1, 37.05, 25.229111),
}


def rows(d6, d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (40.99, 5.39, 1.713),  # 1
        (1273.66, 16.1, None),
        (-47.59, 0.98, 1.68893),
        (69.61, 0.32, None),
        (106.2, 1.89, 1.744),  # 5
        (-64.76, d6, None),
        (49.46, 1.23, 1.76182),
        (24.62, d8, None),
        (-36.64, 4.19, 1.54771),
        (-567.6, 6.52, None),  # 10
        (406.96, 6.5, 1.834),
        (-109.74, 11.85, None),
        (121.48, 11.96, 1.713),
        (-89.83, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4652091A/example-5")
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
