"""Camera lens, 5 elements, 10 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.1551, 0.7895, 1.72916),  # 1
    (8.5918, 0.2924, None),
    (-23.2949, 0.2924, 1.84666),
    (9.378, 0.4587, None),
    (INF, 0.5268, None),  # 5
    (7.9042, 0.2632, 1.51633),
    (2.1197, 1.1696, 1.58904),
    (-9.5086, 1.3818, None),
    (-2.011, 0.3509, 1.72916),
    (-3.5087, 4.358215, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4568151A/embodiment-5")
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
