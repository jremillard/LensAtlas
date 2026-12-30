"""Camera lens, 11 elements, 45.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (57.4322, 4.97, 1.71615),  # 1
    (-208.711, 0.651, None),
    (22.1251, 3.355, 1.48915),
    (14.6316, 6.348, None),
    (-33.8819, 2.0, 1.67158),  # 5
    (37.0659, 1.962, None),
    (-260.6315, 6.548, 1.48915),
    (26.8439, 3.5, 1.85504),
    (-244.0879, 2.01, None),
    (INF, 3.443, None),  # 10
    (-48.2322, 5.0, 1.48915),
    (-15.8482, 2.294, 1.63004),
    (-29.9018, 15.654, None),
    (-76.5997, 3.65, 1.80642),
    (42.2078, 6.907, 1.48915),  # 15
    (-43.2021, 8.936, None),
    (108.075, 8.821, 1.49845),
    (-43.6766, 2.0, None),
    (76.2644, 4.0, 1.48915),
    (1917.4776, 1.701, None),  # 20
    (INF, 2.0, 1.51825),
    (INF, 2.0, None),
    (INF, 18.0, 1.51825),
    (INF, 4.0, None),
    (INF, 55.0, 1.58566),  # 25
    (INF, 1.0, None),
    (INF, 10.0, 1.51825),
    (INF, 1.240582, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-4")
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
