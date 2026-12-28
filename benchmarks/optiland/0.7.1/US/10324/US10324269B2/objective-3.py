"""US10324269B2/objective-3: microscope objective, 15 elements, 3 mm, NA 1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius, thickness, index
    (7.1561, 2.737, 1.7847),  # 1
    (9.9919, 4.346, 1.7725),
    (3.1086, 4.018, None),
    (-4.175, 0.57, 1.63775),
    (10.4018, 5.038, 1.43875),  # 5
    (-7.0141, 0.15, None),
    (35.9049, 5.468, 1.43875),
    (-10.3799, 0.249, None),
    (27.1528, 0.485, 1.63775),
    (8.6066, 7.533, 1.43875),  # 10
    (-11.4502, 0.502, 1.63775),
    (-36.573, 0.366, None),
    (10.5162, 3.517, 1.43875),
    (30.4208, 0.474, 1.738),
    (8.042, 6.797, 1.43875),  # 15
    (-16.1699, 0.15, None),
    (132.2999, 1.2, 1.883),
    (-49.7862, 0.15, None),
    (8.8357, 0.924, 1.883),
    (10.0, 0.1, None),  # 20
    (3.2561, 3.705, 1.883),
    (2.8462, 0.667, 1.51633),
    (INF, 0.144, 1.51495),
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10324269B2/objective-3")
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
out["fg1"] = value(build(ROWS[16:22]).paraxial.f2())
out["fg2"] = value(build(ROWS[6:16]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:6]).paraxial.f2())
print(json.dumps(out))
