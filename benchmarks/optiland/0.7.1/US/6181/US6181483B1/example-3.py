"""Wide-angle lens, 10 elements, 2.86 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.14  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.362, 1.2, 1.72342),  # 1
    (11.23, 5.1, None),
    (26.06, 1.0, 1.66672),
    (8.628, 7.3, None),
    (40.629, 3.55, 1.80518),  # 5
    (-17.503, 0.58, None),
    (-98.714, 1.0, 1.835),
    (7.015, 1.68, None),
    (39.985, 1.0, 1.84666),
    (393.671, 8.45, None),  # 10
    (INF, 2.78, None),
    (-23.411, 1.18, 1.835),
    (9.856, 0.36, None),
    (11.532, 2.34, 1.69895),
    (-10.785, 4.47, None),  # 15
    (88.97, 1.0, 1.84666),
    (8.462, 3.04, 1.6516),
    (-21.173, 0.1, None),
    (22.767, 4.38, 1.5168),
    (-13.859, 4.74, None),  # 20
    (INF, 12.8, 1.70154),
    (INF, 3.55, 1.5168),
    (INF, -0.015523, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181483B1/example-3")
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
