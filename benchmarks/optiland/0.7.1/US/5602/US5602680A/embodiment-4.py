"""Zoom projection lens, 11 elements, 90 to 34.8 mm, f/11 to 4.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d20, d22
    1: (1.0, 33.94, -0.01317093),
    2: (12.02, 13.59, -0.09568049),
    3: (31.77, 1.46, 0.01317038),
}


def rows(d4, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-42.99, 1.2, 1.6968),  # 1
        (94.57, 1.6, 1.8052),
        (1266.37, 0.45, None),
        (INF, d4, None),
        (76.63, 4.5, 1.5014),  # 5
        (-110.81, 0.3, None),
        (44.63, 2.8, 1.4866),
        (150.37, 0.09, None),
        (20.16, 7.5, 1.4866),
        (-231.43, 0.22, None),  # 10
        (19.08, 6.3, 1.4565),
        (-65.23, 3.32, 1.9225),
        (14.16, 2.73, None),
        (33.03, 7.42, 1.6734),
        (-12.91, 2.0, 1.9326),  # 15
        (-60.47, 6.5, None),
        (-17.11, 2.0, 1.7545),
        (223.26, 1.65, None),
        (80.08, 6.0, 1.6734),
        (-43.21, d20, None),  # 20
        (INF, 3.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5602680A/embodiment-4")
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
