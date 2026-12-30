"""Symmetrical copying lens, 6 elements, magnification 0.5 to 2, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it
DISTANCE = 1.806317  # of the object

ROWS = [  # radius, thickness, index
    (0.188, 0.04, 1.6485),  # 1
    (0.292, 0.004, None),
    (0.18, 0.019, 1.76182),
    (0.136, 0.054, None),
    (0.547, 0.013, 1.51633),  # 5
    (0.663, 0.064, None),
    (-0.663, 0.013, 1.51633),
    (-0.547, 0.054, None),
    (-0.136, 0.019, 1.76182),
    (-0.18, 0.004, None),  # 10
    (-0.292, 0.04, 1.6485),
    (-0.188, 1.806317, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4907865A/embodiment-1")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
