"""Camera lens, 8 elements, 28.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (39.897, 2.435, 1.52),  # 1
    (19.832, 8.5, None),
    (-111.18, 5.835, 1.802),
    (-55.111, 4.0, None),
    (17.557, 2.18, 1.807),  # 5
    (12.193, 10.789, None),
    (47.013, 2.433, 1.833),
    (-138.976, 3.39, None),
    (-23.286, 9.7, 1.837),
    (-21.573, 0.135, None),  # 10
    (51.904, 3.324, 1.848),
    (26.009, 2.682, None),
    (85.346, 1.0, 1.848),
    (31.429, 4.0, 1.776),
    (-43.746, 40.90726, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4099849A/table-iii")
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
