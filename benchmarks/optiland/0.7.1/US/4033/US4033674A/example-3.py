"""Zoom lens, 29 elements, 24 to 798.16 mm, f/1.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d26, d29, d36, d51
    1: (0.551, 235.6815, 5.9945, 20.5044, 4.1573, 12.8, 19.19705),
    2: (183.9571, 29.5934, 28.6778, 25.3528, 4.7089, 7.4, 19.1382),
    3: (228.884, 7.3484, 5.9945, 23.0322, 12.4295, 2.0, 19.15652),
}


def rows(d8, d13, d16, d26, d29, d36, d51):
    """Surfaces 1 to 51: radius, thickness, index."""
    return [
        (1086.39, 8.0, 1.7552),  # 1
        (283.68, 1.48, None),
        (280.91, 23.31, 1.51633),
        (-1173.0, 0.2, None),
        (289.546, 17.62, 1.51633),  # 5
        (1566.37, 0.2, None),
        (278.268, 13.27, 1.51633),
        (921.723, d8, None),
        (364.93, 3.0, 1.816),
        (70.69, 9.0, None),  # 10
        (-87.0, 2.52, 1.816),
        (96.245, 6.0, 1.92286),
        (-788.25, d13, None),
        (-101.8, 3.02, 1.7859),
        (100.08, 10.0, 1.80518),  # 15
        (-3088.0, d16, None),
        (-2040.0, 6.0, 1.48749),
        (-104.18, 0.2, None),
        (261.69, 6.5, 1.48749),
        (-200.33, 9.11, None),  # 20
        (148.764, 11.38, 1.64),
        (-96.819, 3.5, 1.80518),
        (-786.13, 0.2, None),
        (63.7, 3.0, 1.80518),
        (52.23, 11.04, 1.67),  # 25
        (634.933, d26, None),
        (6990.557, 3.31, 1.71736),
        (8734.535, 2.5, 1.72),
        (141.047, d29, None),
        (235.509, 4.06, 1.92286),  # 30
        (-132.187, 2.5, 1.816),
        (39.589, 8.93, None),
        (-44.352, 2.5, 1.816),
        (176.636, 9.0, None),
        (-59.367, 2.5, 1.816),  # 35
        (-2642.876, d36, None),
        (-753.452, 15.46, 1.60311),
        (-49.472, 0.2, None),
        (133.874, 11.06, 1.60311),
        (-287.402, 3.0, 1.80518),  # 40
        (521.457, 0.2, None),
        (135.472, 7.84, 1.60311),
        (-26689.125, 35.73, None),
        (163.529, 3.0, 1.71736),
        (68.35, 8.24, None),  # 45
        (149.667, 12.82, 1.51633),
        (-151.699, 0.2, None),
        (58.946, 15.84, 1.51633),
        (362.778, 23.0, None),
        (INF, 69.2, 1.51633),  # 50
        (INF, d51, None),  # 51
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4033674A/example-3")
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
