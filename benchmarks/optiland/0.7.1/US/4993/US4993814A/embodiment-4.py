"""Zoom lens, 6 elements, 15.3 to 29.6 mm, f/2.86 to 3.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.77  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (21.282, 0.01, 13.31537),
    2: (13.953, 2.65, 13.31494),
    3: (3.1, 10.213, 13.31375),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (53.829, 1.6, 1.7725),  # 1
        (10.915, 2.7, None),
        (11.998, 2.8, 1.80518),
        (15.886, d4, None),
        (INF, 1.0, None),  # 5
        (13.465, 3.4, 1.781),
        (-29.214, 1.9, None),
        (-13.565, 3.3, 1.7552),
        (13.249, 1.3, None),
        (30.897, 3.6, 1.7725),  # 10
        (-16.004, d11, None),
        (INF, 15.168, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-4")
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
