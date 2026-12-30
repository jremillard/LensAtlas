"""Reproduction lens, 8 elements, 143.7 to 134.6 mm, f/10.9 to 10.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d15, d17
    1: (2.0, 9.22, 45.9, 2.015662),
    2: (7.5, 9.09, 40.53, 1.966102),
}


def rows(d4, d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (20.02, 3.5, 1.6057),  # 1
        (-121.48, 2.2, 1.85),
        (22.62, 1.2, None),
        (INF, d4, None),
        (21.26, 6.8, 1.5176),  # 5
        (-23.94, 2.5, 1.8467),
        (-51.83, d7, None),
        (37.67, 4.5, 1.5927),
        (-26.23, 0.9, None),
        (-21.07, 3.62, 1.85),  # 10
        (48.66, 22.0, None),
        (-17.08, 2.6, 1.7725),
        (-67.38, 4.6, None),
        (711.51, 6.87, 1.6734),
        (-47.56, d15, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5731911A/embodiment-6")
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
