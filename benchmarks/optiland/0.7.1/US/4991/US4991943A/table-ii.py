"""Zoom lens, 17 elements, 20 to 200 mm, f/3.6 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d26, d32
    1: (1.9, 54.2, 0.82, 20.2, 1.27),
    2: (16.7, 28.86, 11.21, 20.35, 1.27),
    3: (24.96, 15.81, 17.39, 18.96, 1.27),
    4: (29.74, 2.9, 18.02, 26.45, 1.27),
}


def rows(d8, d15, d20, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (164.0, 7.0, 1.517),  # 1
        (157.0, 31.75, None),
        (168.42, 3.65, 1.699),
        (60.49, 0.73, None),
        (76.5, 6.5, 1.487),  # 5
        (-112.1, 0.1, None),
        (36.6, 6.55, 1.487),
        (843.3, d8, None),
        (-95.23, 1.8, 1.808),
        (42.06, 2.1, None),  # 10
        (-34.52, 1.39, 1.652),
        (43.14, 0.1, None),
        (27.44, 5.81, 1.728),
        (-17.97, 1.25, 1.772),
        (40.9, d15, None),  # 15
        (134.38, 3.2, 1.694),
        (-33.35, 0.11, None),
        (41.24, 5.0, 1.694),
        (-19.48, 1.35, 1.762),
        (113.67, d20, None),  # 20
        (INF, 1.0, 1.517),
        (INF, 0.5, None),
        (11.14, 2.3, 1.501),
        (24.65, 4.92, None),
        (976.6, 5.44, 1.788),  # 25
        (9.57, d26, None),
        (INF, 3.0, 1.517),
        (INF, 0.0, None),
        (9.88, 4.0, 1.487),
        (25.53, 3.9, None),  # 30
        (INF, 0.76, 1.517),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4991943A/table-ii")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
