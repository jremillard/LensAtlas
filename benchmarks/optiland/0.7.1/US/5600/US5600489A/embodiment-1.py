"""Zoom lens, 6 elements, 209.9 to 185.5 mm, f/6 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d13
    1: (1.474, 2.502, 390.641),
    2: (19.607, 8.147, 252.4426),
    3: (6.8, 21.0, 506.2379),
}


def rows(d2, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-123.71, 3.6, 1.5407),  # 1
        (-466.47, d2, None),
        (53.3, 5.5, 1.713),
        (95.59, 0.3, None),
        (55.0, 5.0, 1.713),  # 5
        (100.0, 3.7, None),
        (488.47, 3.0, 1.5927),
        (37.89, 9.6, None),
        (85.55, 5.8, 1.7495),
        (-208.79, 0.0, None),  # 10
        (INF, d11, None),
        (264.94, 3.5, 1.5174),
        (96.22, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600489A/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
