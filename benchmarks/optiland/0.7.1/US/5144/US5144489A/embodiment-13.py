"""Zoom lens, 10 elements, 32.802 to 83.009 mm, f/3.6 to 9.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (12.7273, 3.159862),
    2: (6.5557, 19.025664),
    3: (1.8765, 49.464388),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.988, 3.3, 1.6172),  # 1
        (41.048, 2.6, None),
        (-31.447, 2.0, 1.84042),
        (14.0, 8.6, 1.58144),
        (-51.41, 0.6, None),  # 5
        (31.859, 1.8, 1.744),
        (INF, 0.5, None),
        (INF, 3.6, 1.54739),
        (-10.723, 1.7, 1.86074),
        (-17.246, 2.3, None),  # 10
        (INF, 1.2, 1.86074),
        (-112.757, d12, None),
        (-24.842, 3.3, 1.79668),
        (-14.883, 2.5, None),
        (-13.611, 1.2, 1.80411),  # 15
        (-54.617, 4.6, None),
        (-14.0, 1.3, 1.59319),
        (-29.539, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-13")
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
