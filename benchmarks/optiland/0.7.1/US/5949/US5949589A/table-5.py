"""Camera lens, 10 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.234, 0.176, 1.84666),  # 1
    (1.592, 0.079, None),
    (1.808, 0.367, 1.835),
    (6.305, 0.008, None),
    (1.32, 0.122, 1.835),  # 5
    (0.668, 0.333, None),
    (3.886, 0.103, 1.835),
    (0.832, 0.378, None),
    (8.824, 0.232, 1.84666),
    (-3.208, 0.381, None),  # 10
    (-5.677, 0.594, 1.5168),
    (-1.046, 1.282, None),
    (-2.233, 0.35, 1.60311),
    (-0.666, 0.122, 1.84666),
    (-1.772, 0.209, None),  # 15
    (-2.895, 0.202, 1.7725),
    (-1.828, 0.008, None),
    (3.577, 0.303, 1.8042),
    (-4.591, 0.718, None),
    (INF, 1.345, 1.5168),  # 20
    (INF, 0.002747, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5949589A/table-5")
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
