"""Telephoto lens, 17 elements, 294.33 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (265.067, 5.2, 1.58913),  # 1
    (-1490.468, 1.0, None),
    (59.582, 12.5, 1.43875),
    (435.993, 2.0, 1.6968),
    (172.557, 26.62, None),  # 5
    (57.861, 2.0, 1.7725),
    (33.305, 13.3, 1.43875),
    (-2433.738, 3.83, None),
    (1376.956, 5.4, 1.62588),
    (-79.834, 1.5, 1.79952),  # 10
    (265.36, 17.02, None),
    (405.447, 2.0, 1.8081),
    (-4629.782, 1.0, 1.64),
    (51.816, 30.4, None),
    (INF, 2.04, None),  # 15
    (43.323, 1.76, 1.84666),
    (28.126, 4.81, 1.48749),
    (-260.562, 12.64, None),
    (76.376, 3.0, 1.80518),
    (-77.0, 1.0, 1.603),  # 20
    (24.084, 2.89, None),
    (-57.663, 1.2, 1.83481),
    (64.994, 3.5, None),
    (45.024, 3.8, 1.651),
    (-77.402, 2.19, None),  # 25
    (40.47, 1.5, 1.755),
    (19.851, 4.5, 1.56732),
    (80.023, 45.051074, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9400371B2/example-1")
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
