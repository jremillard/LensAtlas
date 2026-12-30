"""Zoom projection lens, 12 elements, 100 to 158.97 mm, f/2.3 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d15, d21, d25
    1: (39.86, 27.3, 39.54, 2.76, 38.222274),
    2: (15.98, 41.55, 28.81, 23.12, 38.224008),
    3: (3.17, 53.99, 13.83, 38.48, 38.216276),
}


def rows(d8, d13, d15, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (249.961, 12.42, 1.60311),  # 1
        (-411.372, 0.55, None),
        (205.115, 4.42, 1.51633),
        (58.412, 26.29, None),
        (-76.525, 4.14, 1.51633),  # 5
        (273.991, 1.38, None),
        (144.155, 7.18, 1.80518),
        (477.185, d8, None),
        (238.906, 7.45, 1.834),
        (-238.906, 0.41, None),  # 10
        (236.764, 16.01, 1.72),
        (-56.537, 3.31, 1.76182),
        (-373.8, d13, None),
        (-112.532, 3.31, 1.48749),
        (112.532, d15, None),  # 15
        (-189.788, 17.94, 1.6968),
        (-59.517, 2.76, None),
        (-58.018, 4.97, 1.80518),
        (-105.595, 1.38, None),
        (-1913.013, 11.04, 1.63854),  # 20
        (-201.683, d21, None),
        (205.826, 15.46, 1.63854),
        (-385.215, 9.66, None),
        (INF, 82.82, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285509B1/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
