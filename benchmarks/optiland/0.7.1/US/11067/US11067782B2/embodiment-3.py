"""US11067782B2/embodiment-3: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (14.4571, 3.3935, 1.43875),  # 1
    (110.8752, 0.1757, None),
    (11.157, 3.9573, 1.43875),
    (-276.1137, 3.281, 1.51633),
    (6.0876, 7.1231, None),  # 5
    (-8.2867, 4.2268, 1.51633),
    (8.5084, 4.2866, 1.43875),
    (-19.4509, 1.7691, None),
    (16.6386, 4.2671, 1.43875),
    (-17.8381, 0.1932, None),  # 10
    (24.9974, 2.8123, 1.43875),
    (-43.1423, 3.11, None),
    (8.5666, 3.1063, 1.497),
    (-10.1112, 4.2268, 1.61336),
    (10.4635, 3.0308, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11067782B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
