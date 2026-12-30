"""Enlarging lens for printing plates, 7 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (44.506, 9.212, 1.6031),  # 1
    (120.873, 0.329, None),
    (44.95, 5.264, 1.6031),
    (75.714, 0.329, None),
    (34.01, 2.303, 1.5927),  # 5
    (17.994, 3.948, 1.713),
    (20.178, 24.346, None),
    (-20.661, 2.632, 1.74),
    (-64.297, 0.329, None),
    (-62.544, 5.264, 1.6516),  # 10
    (-30.053, 1.645, None),
    (-96.008, 7.567, 1.757),
    (-37.835, 79.05685, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4045127A/embodiment-3")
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
radius, thickness, index = ROWS[5]
out["fa"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)]))
out["f2_over_f1"] = None  # this program cannot calculate it
print(json.dumps(out))
