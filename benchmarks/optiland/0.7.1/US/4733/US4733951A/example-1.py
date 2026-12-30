"""Microfilm reader zoom lens 62.9 to 132.9 mm, 6.5 to 14 times. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13
    1: (17.336, 4.055),
    2: (4.075, 47.293),
}


def rows(d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (19.146, 7.6, 1.6935),  # 1
        (-21.208, 1.5, 1.7859),
        (28.652, 16.75, None),
        (-216.043, 6.8, 1.48749),
        (-13.501, 2.0, 1.835),  # 5
        (-33.758, 0.2, None),
        (27.871, 4.9, 1.48749),
        (-354.527, d8, None),
        (-65.515, 2.3, 1.7725),
        (28.767, 4.48, 1.7847),  # 10
        (-312.853, 2.3, None),
        (-29.315, 2.5, 1.64),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4733951A/example-1")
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
