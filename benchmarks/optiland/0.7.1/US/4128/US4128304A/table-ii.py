"""Abbe microscope condenser of two cemented pairs, 10.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.52  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 3.74, None),  # 1
    (20.5357, 10.145, 1.6203),
    (-13.2638, 2.0, 1.786),
    (-45.7739, 0.1, None),
    (8.5021, 8.053, 1.66741),  # 5
    (INF, 4.095, 1.786),
    (INF, 0.3, None),
    (INF, 1.25, 1.5244),
    (INF, 0.0003443078, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4128304A/table-ii")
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
