"""Zoom lens, 16 elements, 25.5 to 124 mm, f/3.4 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d19, d29
    1: (1.0, 17.58, 26.54, 39.32791),
    2: (9.53, 11.05, 13.26, 51.30488),
    3: (28.96, 5.68, 1.44, 54.53269),
    4: (34.31, 1.25, 1.53, 58.62938),
}


def rows(d6, d14, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (143.67, 3.0, 1.805),  # 1
        (45.42, 0.03, None),
        (45.12, 13.33, 1.487),
        (-417.52, 0.1, None),
        (43.91, 6.94, 1.868),  # 5
        (143.05, d6, None),
        (99.5, 2.0, 1.86),
        (-85.74, 1.5, 1.856),
        (12.47, 5.26, None),
        (-41.14, 2.0, 1.847),  # 10
        (36.97, 0.2, None),
        (23.01, 6.81, 1.711),
        (-13.81, 2.0, 1.836),
        (-91.05, d14, None),
        (INF, 1.5, None),  # 15
        (29.03, 1.63, 1.847),
        (23.58, 3.32, None),
        (38.96, 4.55, 1.487),
        (-40.98, d19, None),
        (39.92, 6.0, 1.487),  # 20
        (-109.09, 0.5, None),
        (32.42, 8.48, 1.465),
        (-173.96, 2.0, 1.6),
        (29.36, 1.86, None),
        (54.84, 2.05, 1.835),  # 25
        (19.8, 11.48, 1.465),
        (-20.07, 0.79, None),
        (-18.95, 2.5, 1.835),
        (-34.13, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256381A/table-iv")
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
