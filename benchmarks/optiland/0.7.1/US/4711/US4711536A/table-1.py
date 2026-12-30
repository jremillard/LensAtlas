"""Lens with color splitting prism for a scanner, 4 elements, 100 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.54607  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1150.953  # of the object

ROWS = [  # radius, thickness, index
    (40.8811, 12.3943, 1.7762),  # 1
    (605.5802, 7.1967, None),
    (-97.463, 4.6778, 1.72311),
    (32.8888, 2.8787, None),
    (1277.6297, 5.9972, 1.58482),  # 5
    (36.873, 9.3957, 1.83945),
    (-76.9644, 13.9935, None),
    (INF, 59.9723, 1.51825),
    (INF, 24.1546, None),
    (INF, 1.3994, 1.51825),  # 10
    (INF, 2.218902, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4711536A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
