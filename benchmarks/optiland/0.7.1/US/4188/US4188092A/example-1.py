"""Camera lens, 11 elements, 1 mm, f/2. Optiland 0.7.1.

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
    (3.4178, 0.1346, 1.58913),  # 1
    (14.7626, 0.0082, None),
    (1.2691, 0.0612, 1.68893),
    (0.5642, 0.1892, None),
    (1.3099, 0.0979, 1.59551),  # 5
    (2.8093, 0.0938, None),
    (2.6138, 0.0408, 1.58913),
    (0.5419, 0.1744, None),
    (1.8876, 0.1306, 1.80518),
    (-2.9555, 0.5203, 1.62041),  # 10
    (-6.9175, 0.0816, None),
    (19.2176, 0.1714, 1.804),
    (-0.9078, 0.1212, None),
    (-1.1481, 0.0857, 1.6968),
    (-0.7869, 0.0408, 1.80518),  # 15
    (2.096, 0.0551, None),
    (-4.841, 0.1265, 1.6968),
    (-0.9381, 0.0061, None),
    (11.8518, 0.1102, 1.7725),
    (-2.0774, 1.502224, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4188092A/example-1")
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
