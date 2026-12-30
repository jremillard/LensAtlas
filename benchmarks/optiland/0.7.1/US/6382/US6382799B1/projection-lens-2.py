"""Lens for a micromirror projector: projection lens for copying at 1/7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 502.7  # of the object

ROWS = [  # radius, thickness, index
    (55.179, 3.0, 1.4931),  # 1
    (32.871, 5.0, None),
    (49.759, 3.0, 1.4931),
    (-225.536, 1.0, None),
    (16.338, 4.4, 1.618),  # 5
    (36.055, 1.9, 1.54072),
    (14.631, 7.7, None),
    (INF, 14.7, None),
    (-12.34, 1.9, 1.54072),
    (104.809, 2.4, None),  # 10
    (258.924, 4.4, 1.4931),
    (-23.4, 1.0, None),
    (-47.793, 4.0, 1.4931),
    (-22.46, 0.5, None),
    (-172.048, 3.5, 1.4931),  # 15
    (-57.91, 1.5, None),
    (782.234, 3.5, 1.4931),
    (-96.762, 23.87, None),
    (INF, 32.5, 1.5168),
    (INF, 4.0, None),  # 20
    (INF, 3.0, 1.50847),
    (INF, 0.4960945, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6382799B1/projection-lens-2")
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
