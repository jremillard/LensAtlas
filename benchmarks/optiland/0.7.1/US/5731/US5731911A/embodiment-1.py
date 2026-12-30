"""Reproduction lens, 9 elements, 146.1 to 113.3 mm, f/12.3 to 9.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16, d18
    1: (0.12, 19.76, 40.0, 13.72881),
    2: (19.06, 18.23, 22.59, 13.90812),
}


def rows(d4, d12, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (16.36, 3.3, 1.6129),  # 1
        (-100.72, 1.12, 1.85),
        (18.36, 1.81, None),
        (INF, d4, None),
        (23.88, 7.2, 1.5173),  # 5
        (-41.35, 2.37, 1.8335),
        (-89.1, 1.18, None),
        (79.63, 2.97, 1.6204),
        (307.26, 3.46, None),
        (30.31, 6.42, 1.5927),  # 10
        (-22.72, 2.17, 1.85),
        (34.71, d12, None),
        (-15.15, 4.68, 1.7292),
        (-46.4, 8.0, None),
        (249.73, 5.36, 1.7006),  # 15
        (-87.25, d16, None),
        (INF, 3.0, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5731911A/embodiment-1")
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
