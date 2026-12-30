"""Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17, d26
    1: (14.386, 3.568, 4.025, 12.562, 19.42334),
    2: (7.514, 10.944, 7.698, 8.385, 19.36711),
    3: (2.4, 14.633, 14.35, 3.158, 19.43483),
}


def rows(d6, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (121.726, 5.6, 1.7552),  # 1
        (-260.432, 0.2, None),
        (84.578, 2.8, 1.48749),
        (24.744, 9.0, None),
        (-42.886, 2.0, 1.65844),  # 5
        (-378.53, d6, None),
        (68.04, 7.5, 1.717),
        (-28.581, 2.0, 1.84666),
        (-74.342, 0.2, None),
        (111.679, 3.4, 1.7859),  # 10
        (-1320.455, 6.8, None),
        (INF, d12, None),
        (-1171.433, 5.3, 1.84666),
        (-30.248, 2.0, 1.60342),
        (169.168, d15, None),  # 15
        (-35.84, 2.0, 1.58144),
        (171.552, d17, None),
        (-95.333, 2.0, 1.84666),
        (54.919, 11.5, 1.48749),
        (-43.377, 0.2, None),  # 20
        (124.687, 8.6, 1.62041),
        (-111.31, 0.2, None),
        (75.914, 9.3, 1.72342),
        (-380.591, 0.0, None),
        (INF, 44.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075653A/lens-table-7")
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
