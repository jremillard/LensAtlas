"""Zoom lens, 11 elements, 6.18 to 34.919 mm, f/2 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d26
    1: (1.0, 18.42, 12.68, 1.0, 1.320941),
    2: (11.7, 7.72, 8.377, 5.303, 1.320923),
    3: (18.42, 1.0, 1.609, 12.072, 1.320231),
}


def rows(d4, d9, d10, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (24.5467, 1.2, 1.84666),  # 1
        (19.5142, 0.12, None),
        (20.3207, 3.5, 1.72916),
        (122.6814, d4, None),
        (83.5379, 0.9, 1.84666),  # 5
        (7.6564, 2.86, None),
        (-13.2999, 0.8, 1.58144),
        (10.296, 3.3, 1.84666),
        (-28.6984, d9, None),
        (INF, d10, None),  # 10
        (20.0754, 2.3, 1.65844),
        (-75.9867, 0.15, None),
        (21.536, 2.0, 1.65844),
        (822.9372, 0.15, None),
        (20.7525, 2.8, 1.65844),  # 15
        (-21.7699, 0.09, None),
        (-19.0113, 5.0, 1.80518),
        (11.4051, d18, None),
        (9.4236, 1.0, 1.80518),
        (6.7197, 0.43, None),  # 20
        (9.2259, 2.5, 1.7352),
        (-1096.7302, 1.5, None),
        (INF, 3.5, 1.54771),
        (INF, 1.0, None),
        (INF, 0.6, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119237A/embodiment-12")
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
