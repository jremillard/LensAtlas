"""Camera lens, 7 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.432, 9.54, 1.6968),  # 1
    (-461.081, 0.0, None),
    (-461.081, 1.18, 1.69895),
    (41.706, 2.29, None),
    (-99.692, 1.24, 1.54072),  # 5
    (27.255, 2.07, None),
    (41.291, 4.51, 1.62606),
    (-74.939, 10.8, None),
    (-58.038, 3.87, 1.6228),
    (-31.378, 2.46, None),  # 10
    (-22.676, 1.96, 1.58144),
    (1580.834, 0.0, None),
    (1580.834, 7.47, 1.67003),
    (-47.22, 62.28136, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5548447A/table-vi")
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
