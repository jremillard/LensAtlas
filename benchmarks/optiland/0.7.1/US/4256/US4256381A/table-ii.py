"""Zoom lens, 13 elements, 28.6 to 87 mm, f/2.9 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d16, d26
    1: (0.8, 15.1, 16.4, 42.30991),
    2: (10.6, 10.4, 11.3, 47.32008),
    3: (19.0, 6.7, 6.6, 51.98318),
    4: (29.8, 1.8, 0.8, 57.60336),
}


def rows(d6, d13, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (649.67, 3.0, 1.805),  # 1
        (57.37, 1.8, None),
        (58.75, 8.7, 1.7),
        (-237.36, 0.15, None),
        (52.91, 4.3, 1.834),  # 5
        (120.92, d6, None),
        (70.22, 2.0, 1.805),
        (17.07, 5.1, None),
        (-64.49, 2.0, 1.589),
        (25.54, 0.5, None),  # 10
        (22.97, 7.17, 1.699),
        (-18.35, 1.5, 1.804),
        (158.15, d13, None),
        (INF, 1.3, None),
        (61.35, 2.23, 1.723),  # 15
        (-697.26, d16, None),
        (31.91, 4.79, 1.658),
        (-40.93, 0.6, None),
        (-28.41, 13.3, 1.593),
        (40.69, 2.84, None),  # 20
        (-65.65, 3.0, 1.583),
        (-27.15, 0.2, None),
        (50.97, 7.25, 1.517),
        (-23.28, 1.79, None),
        (-20.86, 1.6, 1.847),  # 25
        (-56.24, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256381A/table-ii")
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
