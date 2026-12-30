"""Lens for a micromirror projector: condenser that images the end of a light rod on the panel, magnification 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 16.0  # of the object

ROWS = [  # radius, thickness, index
    (-64.315, 4.5, 1.7725),  # 1
    (-22.913, 9.9, None),
    (-182.799, 4.5, 1.7725),
    (-43.896, 18.8, None),
    (INF, 0.0, None),  # 5
    (155.336, 3.1, 1.80518),
    (29.603, 10.0, 1.62041),
    (-63.674, 260.0, None),
    (95.098, 6.5, 1.7725),
    (INF, 10.0, None),  # 10
    (INF, 22.273, 1.5168),
    (INF, 24.602, 1.5168),
    (INF, 15.958, None),
    (INF, 3.08, 1.50847),
    (INF, 2.602065, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6382799B1/illumination-lens-2")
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
print(json.dumps(out))
