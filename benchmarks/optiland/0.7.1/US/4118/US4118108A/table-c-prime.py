"""Projector zoom lens f/1.3, 1.83 times zoom, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.049  # no value depends on it

POSITIONS = {  # d2, d4, d14
    1: (0.133, 2.18, 0.2833),
    2: (1.967, 0.348, 0.2962),
}


def rows(d2, d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (3.471, 0.19, 1.504),  # 1
        (33.682, d2, None),
        (-11.967, 0.088, 1.651),
        (2.324, d4, None),
        (1.444, 0.215, 1.603),  # 5
        (-4.425, 0.006, None),
        (0.711, 0.307, 1.603),
        (3.563, 0.114, None),
        (-4.91, 0.373, 1.805),
        (0.394, 0.19, None),  # 10
        (0.696, 0.209, 1.744),
        (-1.444, 0.006, None),
        (1.074, 0.126, 1.603),
        (0.92, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4118108A/table-c-prime")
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
