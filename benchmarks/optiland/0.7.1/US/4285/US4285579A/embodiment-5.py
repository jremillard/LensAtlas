"""Symmetric copying lens with four lenses, F/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it
DISTANCE = 1.9256  # of the object

ROWS = [  # radius, thickness, index
    (0.29321, 0.0414, 1.691),  # 1
    (-1.03458, 0.0176, None),
    (-0.47557, 0.0107, 1.56732),
    (0.36869, 0.01425, None),
    (INF, 0.01425, None),  # 5
    (-0.36869, 0.0107, 1.56732),
    (0.47557, 0.0176, None),
    (1.03458, 0.0414, 1.691),
    (-0.29321, 1.925581, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4285579A/embodiment-5")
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
out["lens_1"] = None  # this program cannot calculate it
out["lens_2"] = None  # this program cannot calculate it
print(json.dumps(out))
