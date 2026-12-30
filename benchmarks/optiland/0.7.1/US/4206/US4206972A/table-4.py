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
    (0.5467, 0.064, 1.5343),  # 1
    (1.3161, 0.008, None),
    (0.3852, 0.0845, 1.59424),
    (5.586, 0.032, 1.53187),
    (0.2455, 0.192, None),  # 5
    (4.1004, 0.072, 1.61636),
    (-0.2042, 0.02, 1.61637),
    (0.4122, 0.0584, 1.62508),
    (INF, 0.0696, None),
    (-0.3732, 0.052, 1.60813),  # 10
    (-2.2112, 0.092, 1.59424),
    (-0.4107, 0.1, None),
    (1.5906, 0.108, 1.59424),
    (-0.8462, 0.4543, None),
    (-0.5685, 0.048, 1.51859),  # 15
    (-6.3761, 0.064, None),
    (INF, 0.064, 1.51859),
    (INF, 0.000381, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4206972A/table-4")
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
