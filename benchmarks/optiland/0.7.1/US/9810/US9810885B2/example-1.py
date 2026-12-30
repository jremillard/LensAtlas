"""Camera lens, 7 elements, 5.35 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

ROWS = [  # radius, thickness, index
    (10.137, 2.0, 1.762),  # 1
    (32.8, 0.1, None),
    (5.9, 1.57, 1.72916),
    (2.133, 1.18, None),
    (10.35, 2.4, 1.72151),  # 5
    (25.0, 0.1, None),
    (INF, 0.35, None),
    (-7.232, 0.7, 1.7552),
    (4.025, 1.694, 1.713),
    (-4.7, 0.28, None),  # 10
    (-12.552, 1.15, 1.7725),
    (-5.517, 0.1, None),
    (21.0, 1.22, 1.6779),
    (-18.0, 4.27, None),
    (INF, 1.541, 1.51633),  # 15
    (INF, 0.1, None),
    (INF, 0.4, 1.51633),
    (INF, 0.19229, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9810885B2/example-1")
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
