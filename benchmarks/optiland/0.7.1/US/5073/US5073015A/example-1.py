"""Zoom projection lens, 7 elements, 23.3 to 44.6 mm, f/6.5 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d17
    1: (2.1, 22.8, -0.186236),
    2: (8.5, 15.2, -0.08716421),
    3: (18.9, 9.1, -0.06604081),
}


def rows(d4, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-178.16, 1.0, 1.7883),  # 1
        (15.0, 1.6, None),
        (16.24, 2.7, 1.683),
        (50.96, d4, None),
        (18.26, 2.2, 1.67),  # 5
        (288.26, 0.4, None),
        (10.96, 2.5, 1.72),
        (23.75, 0.6, None),
        (701.39, 2.2, 1.8052),
        (9.24, 2.5, None),  # 10
        (18.96, 2.8, 1.5657),
        (-23.96, 0.0, None),
        (INF, 13.5, None),
        (-13.37, 1.7, 1.4931),
        (-24.2, d15, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5073015A/example-1")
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
