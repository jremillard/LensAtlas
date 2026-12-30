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
    1: (0.135, 2.22, 0.3024),
    2: (2.001, 0.354, 0.3151),
}


def rows(d2, d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (3.24, 0.193, 1.504),  # 1
        (18.049, d2, None),
        (-12.185, 0.09, 1.651),
        (2.366, d4, None),
        (1.388, 0.219, 1.603),  # 5
        (-6.61, 0.006, None),
        (0.762, 0.312, 1.641),
        (3.662, 0.116, None),
        (-4.999, 0.38, 1.805),
        (0.413, 0.18, None),  # 10
        (0.724, 0.193, 1.788),
        (-1.67, 0.006, None),
        (1.094, 0.148, 1.603),
        (0.826, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4118108A/table-b-prime")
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
