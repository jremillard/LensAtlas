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
    (3.1087, 0.7895, 1.816),  # 1
    (8.6269, 0.2924, None),
    (-45.8471, 0.2924, 1.84666),
    (5.4974, 0.4587, None),
    (INF, 0.3811, None),  # 5
    (7.0711, 0.2632, 1.51742),
    (2.3253, 1.1697, 1.58267),
    (-8.9675, 1.3826, None),
    (-2.0356, 0.3509, 1.72916),
    (-3.2616, 4.503014, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4568151A/embodiment-4")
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
