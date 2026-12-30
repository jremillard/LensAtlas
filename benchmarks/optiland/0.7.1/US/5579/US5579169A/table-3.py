"""Wide-angle lens for an underwater camera, 9 elements, 12.1 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.61  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0, 1.33306),  # 1
    (54.988, 8.0, 1.5168),
    (35.0, 20.0, None),
    (108.352, 3.0, 1.67025),
    (20.488, 10.0, None),  # 5
    (62.107, 2.3, 1.6968),
    (15.459, 3.5, None),
    (30.1, 10.9, 1.59507),
    (-16.467, 13.5, 1.79668),
    (-37.374, 10.3, None),  # 10
    (77.574, 1.5, 1.79631),
    (20.537, 4.7, 1.5186),
    (-50.576, 1.0, None),
    (76.226, 5.2, 1.5186),
    (-16.237, 1.5, 1.80518),  # 15
    (-23.312, 1.5, None),
    (INF, 1.2, 1.5168),
    (INF, 38.99403, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579169A/table-3")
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
