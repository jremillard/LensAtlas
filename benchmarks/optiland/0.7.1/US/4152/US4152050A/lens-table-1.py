"""Camera lens, 11 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (194.884, 28.562, 1.618),  # 1
    (383.204, 0.408, None),
    (122.152, 6.121, 1.79952),
    (66.095, 36.968, None),
    (188.309, 4.896, 1.79952),  # 5
    (80.086, 19.504, None),
    (3344.88, 12.241, 1.744),
    (-537.227, 0.408, None),
    (97.621, 4.896, 1.6516),
    (52.645, 21.177, None),  # 10
    (129.087, 4.08, 1.734),
    (54.046, 53.738, 1.64769),
    (-88.815, 7.589, None),
    (-210.541, 42.925, 1.717),
    (-59.557, 0.404, None),  # 15
    (-59.253, 6.12, 1.80518),
    (283.197, 7.222, None),
    (-195.391, 12.241, 1.589),
    (-72.395, 0.408, None),
    (2662.984, 14.281, 1.58913),  # 20
    (-154.893, 197.503046, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4152050A/lens-table-1")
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
