"""Projection lens for film, f = 1, F/5.7, master lens of an anamorphic system. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.2195, 0.0247, 1.81265),  # 1
    (0.5937, 0.0794, 1.51825),
    (-1.4929, 0.0015, None),
    (0.5616, 0.0448, 1.51825),
    (6.6781, 0.0314, None),  # 5
    (4.2353, 0.016, 1.77621),
    (0.4518, 0.0488, None),
    (-0.5076, 0.016, 1.77621),
    (0.3485, 0.0457, 1.85501),
    (6.3524, 0.2932, None),  # 10
    (INF, 0.0073, None),
    (1.6751, 0.0215, 1.69979),
    (-8.001, 0.0015, None),
    (0.4665, 0.0307, 1.71615),
    (1.3164, 0.0817, None),  # 15
    (-0.7268, 0.1169, 1.73429),
    (0.7269, 0.0191, None),
    (-585.5295, 0.0304, 1.71615),
    (-0.7369, 0.0015, None),
    (1.8553, 0.0377, 1.71615),  # 20
    (-0.9421, 1.330401, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5648871A/master-lens-1")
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
