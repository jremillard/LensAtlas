"""Camera lens, 10 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.7125, 0.1509, 1.58913),  # 1
    (7.2659, 0.007, None),
    (1.4893, 0.0526, 1.54869),
    (0.4495, 0.1937, None),
    (0.8255, 0.0842, 1.8061),  # 5
    (1.6042, 0.0681, None),
    (4.2025, 0.0351, 1.59551),
    (0.5165, 0.1084, None),
    (1.9171, 0.1158, 1.80518),
    (-1.867, 0.3538, 1.54869),  # 10
    (INF, 0.0772, None),
    (2.6999, 0.1719, 1.7725),
    (-0.7704, 0.0616, None),
    (-0.9343, 0.0351, 1.80518),
    (1.5313, 0.0766, None),  # 15
    (-1.6006, 0.0807, 1.6968),
    (-0.8102, 0.0053, None),
    (8.2287, 0.1193, 1.6968),
    (-1.1918, 1.287998, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4188092A/example-2")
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
