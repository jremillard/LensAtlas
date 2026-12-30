"""Zoom lens, 11 elements, 103 to 197 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d21
    1: (1.43, 12.6, 4.0, 39.407258),
    2: (44.1, 7.17, 2.32, 39.42022),
    3: (66.09, 1.83, 4.0, 39.389452),
}


def rows(d4, d9, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (122.19, 2.5, 1.76182),  # 1
        (61.12, 1.2, None),
        (62.09, 9.0, 1.60729),
        (-335.0, d4, None),
        (-112.4, 1.6, 1.713),  # 5
        (111.92, 4.7, None),
        (-89.96, 1.6, 1.6968),
        (32.55, 4.0, 1.80518),
        (118.98, d9, None),
        (184.12, 6.8, 1.58904),  # 10
        (-28.94, 1.5, 1.80518),
        (-44.98, d12, None),
        (INF, 1.5, None),
        (41.4, 7.0, 1.61117),
        (-226.83, 0.9, None),  # 15
        (-108.81, 1.9, 1.84666),
        (978.6, 65.28, None),
        (-24.67, 1.78, 1.6968),
        (-47.73, 0.15, None),
        (91.58, 3.6, 1.5927),  # 20
        (-14415.58, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4618220A/example-3")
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
