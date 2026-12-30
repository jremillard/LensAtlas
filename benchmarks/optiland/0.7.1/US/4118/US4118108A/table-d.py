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

POSITIONS = {  # d2, d4, d13
    1: (0.136, 2.226, 0.4392),
    2: (2.007, 0.355, 0.4526),
}


def rows(d2, d4, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (3.249, 0.194, 1.504),  # 1
        (18.098, d2, None),
        (-9.679, 0.09, 1.652),
        (2.501, d4, None),
        (1.392, 0.219, 1.603),  # 5
        (-6.628, 0.006, None),
        (0.775, 0.313, 1.641),
        (3.993, 0.116, None),
        (-3.249, 0.316, 1.805),
        (-0.522, 0.064, 1.762),  # 10
        (0.411, 0.181, None),
        (0.685, 0.194, 1.788),
        (-2.267, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4118108A/table-d")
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
