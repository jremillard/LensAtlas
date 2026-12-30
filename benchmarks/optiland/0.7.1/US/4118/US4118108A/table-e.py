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
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d14
    1: (0.136, 2.229, 0.4128),
    2: (2.009, 0.355, 0.4285),
}


def rows(d2, d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (3.744, 0.191, 1.504),  # 1
        (66.833, d2, None),
        (-6.041, 0.09, 1.651),
        (2.966, d4, None),
        (1.393, 0.22, 1.603),  # 5
        (-6.636, 0.006, None),
        (0.765, 0.313, 1.641),
        (4.015, 0.116, None),
        (-3.253, 0.317, 1.805),
        (-1.012, 0.006, None),  # 10
        (-1.012, 0.064, 1.762),
        (0.415, 0.181, None),
        (0.675, 0.194, 1.788),
        (-2.559, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4118108A/table-e")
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
