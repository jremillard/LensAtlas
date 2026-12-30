"""Camera lens, 6 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (41.9452, 7.3333, 1.883),  # 1
    (48.7535, 0.3333, None),
    (35.9194, 7.0, 1.883),
    (57.7933, 4.6667, None),
    (596.2729, 2.9026, 1.84666),  # 5
    (32.2834, 2.5543, None),
    (51.1059, 9.9157, 1.72),
    (-284.3712, 1.4667, None),
    (INF, 10.9788, None),
    (623.4936, 15.6985, 1.8061),  # 10
    (-87.3058, 5.3328, None),
    (-50.1661, 4.6822, 1.58267),
    (-250.0457, 40.262244, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4645312A/embodiment-3")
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
