"""Wide-angle lens, 7 elements, 1.25 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.063  # no value depends on it

ROWS = [  # radius, thickness, index
    (19.3535, 1.0, 1.7859),  # 1
    (4.0773, 2.76, None),
    (9.0859, 1.0, 1.6516),
    (2.7499, 2.2, None),
    (-118.2435, 1.0, 1.62041),  # 5
    (3.9697, 1.0, None),
    (27.201, 2.3, 1.80518),
    (-4.6638, 1.698, None),
    (INF, 1.442, None),
    (38.9491, 1.0, 1.78472),  # 10
    (2.7504, 3.4, 1.60311),
    (-4.5678, 0.2, None),
    (7.0225, 2.0, 1.48749),
    (-18.9282, 1.379, None),
    (INF, 2.081, 1.51633),  # 15
    (INF, 0.52, None),
    (INF, 0.52, 1.51633),
    (INF, 0.5, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7633688B2/example-6")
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
