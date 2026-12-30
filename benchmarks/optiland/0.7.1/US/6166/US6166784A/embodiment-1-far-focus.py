"""Endoscope lens with switchable liquid crystal lenses, focused at 18.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.074  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.655, 0.8, 1.88),  # 1
    (2.206, 2.85, None),
    (7.352, 0.7, 1.85),
    (25.586, 0.85, None),
    (INF, 0.154, None),  # 5
    (INF, 0.48, 1.88),
    (27.008, 0.02, 1.52),
    (INF, 0.3, 1.88),
    (INF, 0.02, 1.52),
    (-27.008, 0.48, 1.88),  # 10
    (INF, 0.6, None),
    (INF, 2.0, 1.59),
    (-2.439, 0.5, 1.85),
    (-4.515, 0.1, None),
    (6.855, 1.42, 1.73),  # 15
    (-32.264, 0.1, None),
    (5.532, 3.07, 1.73),
    (-4.295, 0.6, 1.85),
    (21.64, 1.39, None),
    (INF, 0.7, 1.52),  # 20
    (INF, -0.0007569694, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6166784A/embodiment-1-far-focus")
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
