"""Camera lens, 10 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.5618, 0.064, 1.51678),  # 1
    (1.2451, 0.008, None),
    (0.3873, 0.091, 1.56606),
    (13.2801, 0.032, 1.53187),
    (0.259, 0.178, None),  # 5
    (1.9199, 0.072, 1.56606),
    (-0.1922, 0.024, 1.56028),
    (0.3049, 0.0642, 1.58213),
    (-24.0242, 0.0698, None),
    (-0.3543, 0.044, 1.67764),  # 10
    (-3.912, 0.1077, 1.62554),
    (-0.3965, 0.0898, None),
    (1.5288, 0.108, 1.59424),
    (-1.0407, 0.4791, None),
    (-0.5618, 0.048, 1.51859),  # 15
    (-5.6313, 0.0391, None),
    (INF, 0.064, 1.54983),
    (INF, 0.000432, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4206972A/table-1")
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
