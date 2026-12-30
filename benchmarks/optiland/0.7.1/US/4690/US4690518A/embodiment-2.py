"""Wide angle copying lens, symmetric, 0.5 to 2 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (18.747, 4.618, 1.63854),  # 1
    (31.562, 0.774, None),
    (17.913, 1.767, 1.74077),
    (13.282, 6.156, None),
    (-344.953, 1.468, 1.49831),  # 5
    (-242.842, 4.024, None),
    (242.842, 1.468, 1.49831),
    (344.953, 6.156, None),
    (-13.282, 1.767, 1.74077),
    (-17.913, 0.774, None),  # 10
    (-31.562, 4.618, 1.63854),
    (-18.747, 80.67775, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690518A/embodiment-2")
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
