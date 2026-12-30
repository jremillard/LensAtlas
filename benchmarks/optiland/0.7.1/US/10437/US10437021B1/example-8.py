"""Camera lens, 10 elements, 18.6 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.93  # no value depends on it

ROWS = [  # radius, thickness, index
    (-64.53, 0.75, 1.57),  # 1
    (16.82, 8.43, None),
    (-17.03, 7.42, 1.88),
    (-22.5, 0.1, None),
    (39.73, 3.19, 2.0),  # 5
    (-169.81, 14.72, None),
    (INF, 0.0, None),
    (70.55, 2.93, 1.57),
    (-33.6, 0.49, 1.85),
    (18.6, 4.45, 1.5),  # 10
    (-30.36, 0.15, None),
    (23.8, 5.03, 1.74),
    (33.02, 18.76, None),
    (41.1, 2.73, 2.0),
    (-118.59, 0.1, None),  # 15
    (23.28, 4.62, 1.5),
    (-62.49, 0.72, 1.73),
    (21.53, 2.0, None),
    (INF, 0.5, 1.52),
    (INF, 6.91, None),  # 20
    (INF, 0.7, 1.52),
    (INF, 0.4, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437021B1/example-8")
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
