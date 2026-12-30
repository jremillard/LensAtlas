"""Lens that projects a flat mask onto a strongly curved surface, 1/5 size. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.92  # no value depends on it
DISTANCE = 75.0  # of the object

ROWS = [  # radius, thickness, index
    (87.98, 3.2, 1.5168),  # 1
    (-27.53, 0.16, None),
    (21.43, 3.2, 1.5168),
    (-49.38, 0.8, None),
    (-17.38, 1.6, 1.6727),  # 5
    (-53.82, 4.8, None),
    (45.0, 1.6, 1.6727),
    (23.15, 0.8, None),
    (28.5, 3.2, 1.5168),
    (-28.5, 0.16, None),  # 10
    (24.06, 3.2, 1.5168),
    (-24.06, 2.7, None),
    (INF, 9.0, 1.5168),
    (-9.01, 0.0, None),
    (-9.01, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5347398A/example")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
