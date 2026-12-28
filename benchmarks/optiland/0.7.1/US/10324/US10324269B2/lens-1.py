"""US10324269B2/lens-1: microscope objective, 14 elements, 3 mm, NA 1.5. Optiland 0.7.1.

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
    (7.3475, 2.719, 1.7847),  # 1
    (11.08, 4.361, 1.7725),
    (3.3463, 4.272, None),
    (-3.7146, 0.578, 1.63775),
    (12.7768, 5.386, 1.43875),  # 5
    (-6.3796, 0.15, None),
    (24.5259, 5.141, 1.43875),
    (-12.2183, 0.25, None),
    (32.0204, 0.564, 1.63775),
    (7.8092, 7.275, 1.43875),  # 10
    (-14.4615, 0.565, 1.63775),
    (-45.4925, 0.311, None),
    (10.2544, 3.659, 1.43875),
    (28.0828, 0.573, 1.738),
    (8.042, 7.376, 1.43875),  # 15
    (-13.0236, 0.15, None),
    (7.6719, 1.306, 1.883),
    (10.0, 0.1, None),
    (3.3067, 3.649, 1.883),
    (3.0323, 0.756, 1.51633),  # 20
    (INF, 0.152, 1.51495),
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10324269B2/lens-1")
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
out["fg1"] = value(build(ROWS[16:20]).paraxial.f2())
out["fg2"] = value(build(ROWS[6:16]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:6]).paraxial.f2())
print(json.dumps(out))
