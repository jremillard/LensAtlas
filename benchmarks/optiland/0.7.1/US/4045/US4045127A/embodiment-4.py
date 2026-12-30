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
    (43.438, 9.03, 1.6031),  # 1
    (86.163, 0.323, None),
    (47.66, 5.16, 1.6031),
    (94.984, 0.323, None),
    (31.502, 2.258, 1.5927),  # 5
    (16.622, 3.87, 1.734),
    (19.767, 24.51, None),
    (-19.187, 2.58, 1.7495),
    (-90.487, 5.16, 1.6385),
    (-27.87, 1.613, None),  # 10
    (-92.546, 7.418, 1.757),
    (-36.289, 79.26089, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4045127A/embodiment-4")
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
