"""Zoom lens, 15 elements, 1 to 11.51 mm, f/1.65 to 2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.05  # no value depends on it

POSITIONS = {  # d11, d17, d19, d36
    1: (0.16, 3.0, 1.17, 1.332964),
    2: (2.54, 0.48, 1.31, 1.331537),
    3: (3.33, 0.7, 0.29, 1.347589),
}


def rows(d11, d17, d19, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (38.7375, 0.2626, 1.60311),  # 1
        (12.2336, 0.7002, None),
        (INF, 0.2101, 1.523),
        (INF, 0.5777, 1.4165),
        (INF, 0.2101, 1.523),  # 5
        (INF, 0.1751, None),
        (7.7081, 0.2451, 1.84666),
        (3.9667, 1.1028, 1.60311),
        (-19.8893, 0.035, None),
        (3.7864, 0.6127, 1.7725),  # 10
        (10.5603, d11, None),
        (8.0018, 0.1225, 1.7725),
        (1.1709, 0.5094, None),
        (-5.315, 0.105, 1.713),
        (1.9159, 0.1663, None),  # 15
        (2.0181, 0.3501, 1.84666),
        (13.0216, d17, None),
        (-2.4853, 0.14, 1.713),
        (-32.276, d19, None),
        (INF, 0.3501, None),  # 20
        (10.0139, 0.5252, 1.51823),
        (-3.4547, 0.0263, None),
        (4.9535, 0.4726, 1.60311),
        (-11.3311, 0.0263, None),
        (3.804, 0.3676, 1.51633),  # 25
        (24.4906, 0.1838, None),
        (-5.1796, 0.14, 1.80518),
        (10.8253, 1.14, None),
        (3.5539, 0.4201, 1.51633),
        (-10.1088, 0.0263, None),  # 30
        (1.8311, 0.1751, 1.84666),
        (1.4193, 0.1663, None),
        (2.5917, 0.3676, 1.48749),
        (6.8372, 0.8753, None),
        (INF, 0.8753, 1.51633),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677792A/embodiment-3")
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
