"""Laser scanning lens, 6 elements, 100 to 70 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d5, d13
    1: (10.0, 3.5, 141.150887),
    2: (24.75, 17.92, 111.978786),
}


def rows(d1, d5, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-65.331, 4.71, 1.6),
        (-31.88, 4.0, None),
        (-18.857, 3.8, 1.67),
        (-88.425, d5, None),  # 5
        (-94.426, 16.47, 1.65),
        (-49.334, 0.5, None),
        (-173.86, 17.0, 1.6),
        (-78.584, 0.29, None),
        (-2461.05, 14.5, 1.6),  # 10
        (-143.2, 0.5, None),
        (671.0, 15.0, 1.6),
        (-274.69, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4917483A/table-10")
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
