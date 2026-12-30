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
DISTANCE = 1.9132  # of the object

ROWS = [  # radius, thickness, index
    (0.30394, 0.0555, 1.72),  # 1
    (-0.69051, 0.0132, None),
    (-0.44054, 0.0169, 1.6398),
    (0.37475, 0.0159, None),
    (INF, 0.0159, None),  # 5
    (-0.37475, 0.0169, 1.6398),
    (0.44054, 0.0132, None),
    (0.69051, 0.0555, 1.72),
    (-0.30394, 1.913235, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4285579A/embodiment-7")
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
