"""Endoscope objective, 4 elements, 0.57631 mm, f/4.992. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.029  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.9),  # 1
    (0.4939, 0.2477, None),
    (INF, 0.5, 1.494),
    (INF, 0.03, None),
    (1.8448, 0.9078, 1.816),  # 5
    (-1.1932, 0.03, None),
    (INF, 0.06, None),
    (INF, 0.5, 1.494),
    (INF, 0.03, None),
    (1.0192, 0.6014, 1.51633),  # 10
    (-0.6831, 0.2, 1.92286),
    (-1.9523, 0.2131, None),
    (INF, 0.4, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.4, 1.52),  # 15
    (INF, 0.01, 1.56),
    (INF, 0.019, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6558316B2/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
