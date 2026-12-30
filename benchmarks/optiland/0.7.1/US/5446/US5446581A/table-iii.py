"""Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 120 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

ROWS = [  # radius, thickness, index
    (-513.31095, 2.5, 4.02461),  # 1
    (107.1153, 45.0, None),
    (49.13908, 2.5, 4.02461),
    (36.94364, 5.0, None),
    (252.05523, 4.5, 3.425406),  # 5
    (-141.8703, 50.0, None),
    (-117.37876, 3.5, 3.425406),
    (-68.33107, 1.0, None),
    (19.50573, 3.5, 3.425406),
    (24.59003, 5.0, None),  # 10
    (INF, 10.699595, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5446581A/table-iii")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
