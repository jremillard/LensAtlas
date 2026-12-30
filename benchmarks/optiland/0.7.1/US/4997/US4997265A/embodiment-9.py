"""Reproduction lens, 6 elements, 168.51 mm, f/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (4.413, 7.514, 8.922, 3.005, 486.0531),
    2: (1.315, 10.612, 10.612, 1.315, 356.8652),
    3: (3.005, 8.922, 7.514, 4.413, 227.6746),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-58.714, 3.417, 1.70154),  # 1
        (-338.595, d2, None),
        (321.739, 10.328, 1.6935),
        (-59.491, d4, None),
        (-41.37, 9.117, 1.7552),  # 5
        (-51.481, 0.558, None),
        (INF, 0.558, None),
        (51.481, 9.117, 1.7552),
        (41.37, d9, None),
        (59.491, 10.328, 1.6935),  # 10
        (-321.739, d11, None),
        (338.595, 3.417, 1.70154),
        (58.714, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/embodiment-9")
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
