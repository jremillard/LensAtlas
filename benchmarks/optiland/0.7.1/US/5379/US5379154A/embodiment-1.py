"""Zoom lens, 12 elements, 39 to 102 mm, f/4.08 to 8.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d23
    1: (3.2347, 15.0298, 8.973618),
    2: (10.3035, 7.2691, 31.087808),
    3: (17.0677, 3.1954, 48.896995),
}


def rows(d6, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-114.155, 1.5, 1.80384),  # 1
        (34.074, 1.0, None),
        (34.383, 5.3, 1.6172),
        (-45.27, 0.1, None),
        (30.065, 2.6, 1.62041),  # 5
        (73.586, d6, None),
        (-22.875, 1.1, 1.80411),
        (13.576, 3.1, 1.74),
        (-88.72, 0.8, None),
        (-491.918, 2.0, 1.5168),  # 10
        (-19.079, 2.0, None),
        (INF, 2.0, None),
        (-14.37, 5.7, 1.5186),
        (-9.069, 1.4, 1.86074),
        (-13.774, 0.1, None),  # 15
        (70.726, 2.7, 1.5186),
        (-26.349, d17, None),
        (-47.072, 3.4, 1.7552),
        (-18.922, 2.2, None),
        (-17.796, 1.3, 1.84042),  # 20
        (-124.763, 4.0, None),
        (-16.876, 1.4, 1.6968),
        (-46.779, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5379154A/embodiment-1")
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
