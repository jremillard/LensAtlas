"""Zoom lens, 12 elements, 13.34 to 63.38 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.67  # no value depends on it

POSITIONS = {  # d5, d10, d13
    1: (1.53, 20.04, 7.28),
    2: (16.34, 11.62, 0.88),
    3: (20.1, 1.48, 7.27),
}


def rows(d5, d10, d13):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (87.78, 2.0, 1.80518),  # 1
        (36.48, 7.9, 1.58913),
        (-98.96, 0.15, None),
        (28.34, 4.8, 1.58913),
        (92.83, d5, None),  # 5
        (-743.0, 0.9, 1.697),
        (12.49, 2.88, None),
        (-16.9, 0.9, 1.6935),
        (12.94, 4.0, 1.80518),
        (-860.62, d10, None),  # 10
        (39.17, 5.2, 1.62374),
        (-17.26, 0.9, 1.80518),
        (-42.56, d13, None),
        (INF, 7.5, 1.51633),
        (INF, 2.0, None),  # 15
        (INF, 2.5, None),
        (31.3, 2.7, 1.713),
        (-65.65, 1.8, None),
        (-27.22, 1.6, 1.80518),
        (-46.68, 16.0, None),  # 20
        (21.08, 0.9, 1.84666),
        (12.95, 1.5, None),
        (16.98, 2.8, 1.6968),
        (-80.24, 5.0, None),
        (INF, 5.0, 1.51633),  # 25
        (INF, 5.0, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4544250A/table-1")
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
