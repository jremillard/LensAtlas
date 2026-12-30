"""Camera lens, 7 elements, 16 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.328, 2.58, 1.7432),  # 1
    (212.1, 0.3, None),
    (10.726, 2.62, 1.54814),
    (6.15, 2.0, None),
    (INF, 3.05, None),  # 5
    (INF, 2.77, None),
    (-6.813, 2.63, 1.74077),
    (-1775.627, 3.5, 1.7725),
    (-10.583, 0.3, None),
    (77.633, 3.45, 1.7725),  # 10
    (-22.816, 0.3, None),
    (20.494, 2.25, 1.84666),
    (11.304, 1.27, None),
    (13.022, 3.53, 1.7432),
    (200.52, 9.74, None),  # 15
    (INF, 0.75, 1.51633),
    (INF, 0.501217, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9170398B2/example-4")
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
