"""Reproduction lens, 8 elements, 141 to 134.8 mm, f/11 to 10.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15, d17
    1: (2.6, 22.0, 47.41, 0.01014299),
    2: (6.03, 18.81, 47.18, -0.004808395),
}


def rows(d4, d11, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (21.09, 4.41, 1.5407),  # 1
        (-86.1, 2.6, 1.805),
        (24.99, 1.3, None),
        (INF, d4, None),
        (19.07, 7.0, 1.5111),  # 5
        (-22.21, 2.2, 1.805),
        (-56.68, 12.55, None),
        (103.13, 6.55, 1.74),
        (-44.0, 1.91, None),
        (-15.88, 3.5, 1.805),  # 10
        (202.87, d11, None),
        (-43.15, 2.01, 1.7883),
        (863.09, 1.01, None),
        (84.49, 5.03, 1.5927),
        (-68.99, d15, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5731911A/embodiment-5")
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
