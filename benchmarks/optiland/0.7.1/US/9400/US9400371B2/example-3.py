"""Telephoto lens, 16 elements, 295.83 mm, f/4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (231.456, 5.6, 1.48749),  # 1
    (-784.109, 1.0, None),
    (90.0, 12.05, 1.43875),
    (-271.291, 1.0, None),
    (-294.655, 2.0, 1.72916),  # 5
    (781.057, 35.27, None),
    (INF, 0.0, None),
    (71.571, 2.0, 1.816),
    (45.0, 8.13, 1.43875),
    (198.96, 1.44, None),  # 10
    (INF, 2.5, None),
    (INF, 26.61, None),
    (231.285, 2.3, 1.92286),
    (-914.014, 0.9, None),
    (-411.494, 1.0, 1.883),  # 15
    (65.828, 29.25, None),
    (52.334, 3.0, 1.801),
    (-592.949, 2.0, None),
    (INF, 1.85, None),
    (1074.65, 1.0, 1.84666),  # 20
    (30.6, 3.92, 1.51633),
    (2693.557, 10.92, None),
    (325.054, 3.0, 1.80518),
    (-43.0, 1.0, 1.603),
    (36.884, 4.4, None),  # 25
    (-88.302, 1.2, 1.83481),
    (49.112, 3.5, None),
    (93.257, 3.15, 1.6393),
    (-60.457, 1.87, None),
    (37.18, 1.99, 1.51823),  # 30
    (57.0, 0.0, None),
    (57.0, 2.0, 1.84666),
    (72.0, 53.037414, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9400371B2/example-3")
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
