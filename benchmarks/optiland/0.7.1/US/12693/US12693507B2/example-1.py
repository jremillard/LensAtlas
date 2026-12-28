"""US12693507B2/example-1: microscope objective, 17 elements, 3.34 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.684

ROWS = [  # radius, thickness, index
    (8.336, 5.0, 1.8),  # 1
    (-12.514, 0.85, 1.66382),
    (-74.32, 0.9, 1.7),
    (4.497, 3.01, None),
    (-3.61, 7.24, 1.85026),  # 5
    (-68.128, 4.26, 1.43425),
    (-7.224, 0.2, None),
    (-15.117, 0.85, 1.73211),
    (29.055, 4.7, 1.43425),
    (-12.668, 0.9, None),  # 10
    (24.461, 7.53, 1.43385),
    (-11.28, 0.85, 1.7432),
    (-27.743, 0.2, None),
    (31.348, 2.18, 1.79504),
    (58.693, 0.2, None),  # 15
    (14.74, 8.17, 1.43385),
    (-21.429, 0.6, 1.673),
    (50.85, 0.2, None),
    (14.628, 7.11, 1.49782),
    (-16.911, 0.95, 1.55298),  # 20
    (-103.938, 0.2, None),
    (6.923, 3.36, 1.49782),
    (9.727, 0.15, None),
    (3.746, 3.44, 1.95375),
    (2.033, 0.7, 1.4585),  # 25
    (INF, 0.1, 1.39847),
    (INF, 0.17, 1.52439),
    (INF, 0.23, 1.39847),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12693507B2/example-1")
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
