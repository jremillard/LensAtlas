"""Camera lens, 6 elements, 7 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.35  # no value depends on it

ROWS = [  # radius, thickness, index
    (7.644, 1.0, 1.6968),  # 1
    (4.287, 1.51, None),
    (-53.842, 1.0, 1.6968),
    (12.558, 2.4, None),
    (INF, 6.72, 1.8061),  # 5
    (INF, 1.0, None),
    (INF, 0.0, None),
    (18.599, 2.47, 1.68893),
    (-9.812, 0.2, None),
    (6.461, 2.84, 1.51633),  # 10
    (-6.461, 2.53, 1.80518),
    (5.679, 1.73, None),
    (58.801, 2.22, 1.6968),
    (-7.149, 5.208, None),
    (INF, 4.53, 1.54771),  # 15
    (INF, 0.8, 1.5242),
    (INF, 0.999504, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-1")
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
