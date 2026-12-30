"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d18
    1: (51.77, 38.512584),
    2: (1.05, 58.474286),
}


def rows(d6, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (95.636, 2.37, 1.7847),  # 1
        (30.107, 11.3, None),
        (-96.301, 1.71, 1.7725),
        (117.179, 2.48, None),
        (65.123, 6.4, 1.7847),  # 5
        (-159.522, d6, None),
        (135.394, 3.7, 1.4875),
        (-101.971, 0.1, None),
        (25.66, 6.85, 1.51633),
        (104.695, 0.1, None),  # 10
        (39.143, 4.5, 1.4875),
        (106.69, 5.76, None),
        (-67.737, 5.66, 1.71736),
        (23.237, 3.17, None),
        (65.718, 7.49, 1.713),  # 15
        (-25.189, 2.21, None),
        (-21.751, 1.5, 1.744),
        (-42.755, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4607918A/embodiment-2")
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
