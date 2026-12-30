"""Camera lens, 10 elements, 157 mm, f/2.88. Optiland 0.7.1.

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
    (72.427, 7.5, 1.4931),  # 1
    (-1440.237, 0.3, None),
    (47.753, 8.0, 1.4931),
    (199.5, 0.3, None),
    (41.436, 6.2, 1.72),  # 5
    (85.513, 1.6, None),
    (147.036, 4.4, 1.721),
    (26.936, 20.0, None),
    (INF, 1.4, None),
    (-1169.071, 3.237, 1.7552),  # 10
    (-32.754, 2.428, 1.7106),
    (45.98, 5.568, None),
    (-70.516, 2.428, 1.58144),
    (-169.359, 9.33, None),
    (INF, 6.922, None),  # 15
    (64.851, 3.965, 1.48749),
    (-71.659, 22.296, None),
    (-34.293, 1.6, 1.72342),
    (-270.051, 2.872, None),
    (119.655, 4.09, 1.7106),  # 20
    (-60.701, 27.994271, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-11")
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
