"""Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (16.359, 4.586, 1.159961),
    2: (7.582, 7.532, 1.157812),
    3: (1.0, 11.951, 1.152302),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (219.5134, 1.0, 1.7725),  # 1
        (9.64, 3.0363, None),
        (11.947, 1.9, 1.80518),
        (17.7744, d4, None),
        (22.3008, 1.9, 1.757),  # 5
        (-21.5575, 0.2, None),
        (7.6777, 3.4103, 1.53172),
        (-14.6228, 3.7264, 1.78472),
        (5.7788, 5.9343, None),
        (18.1354, 1.9, 1.7725),  # 10
        (-41.9515, d11, None),
        (INF, 0.6, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175649A/embodiment-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
