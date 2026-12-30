"""Zoom objective of a viewfinder that also sends out a measuring beam, 9.95 to 26.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (6.19, 7.45, 17.4461),
    2: (0.75, 0.75, 29.377),
}


def rows(d2, d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (48.404, 0.9, 1.62041),  # 1
        (7.653, d2, None),
        (9.313, 1.4, 1.51633),
        (11.388, d4, None),
        (11.463, 2.0, 1.51633),  # 5
        (-12.462, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781281A/embodiment-2")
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
