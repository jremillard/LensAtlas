"""Endoscope lens with switchable liquid crystal lenses, focused at 8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.078  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.45, 1.88),  # 1
    (1.007, 0.73, None),
    (5.905, 2.12, 1.77),
    (-1.999, 0.1, None),
    (INF, 0.0, None),  # 5
    (INF, 0.37, 1.52),
    (INF, 0.02, 1.76),
    (-16.807, 0.3, 1.52),
    (28.685, 0.02, 1.52),
    (INF, 0.37, 1.52),  # 10
    (INF, 0.03, None),
    (INF, 0.62, 1.51),
    (INF, 0.16, None),
    (5.781, 1.3, 1.7),
    (-1.442, 0.28, 1.85),  # 15
    (-5.018, 0.1, None),
    (INF, 0.4, 1.52),
    (INF, 0.871, None),
    (INF, 1.0, 1.52),
    (INF, 1.25, 1.53),  # 20
    (INF, -0.06328771, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6166784A/embodiment-3-near-focus-a")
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
