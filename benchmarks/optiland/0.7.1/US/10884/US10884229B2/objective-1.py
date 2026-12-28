"""US10884229B2/objective-1: microscope objective, 15 elements, 3 mm, NA 1.407. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.442

ROWS = [  # radius, thickness, index
    (7.7389, 4.0191, 1.738),  # 1
    (88.9884, 2.0575, None),
    (-19.7083, 0.6719, 1.7725),
    (4.2921, 2.7299, None),
    (-3.2192, 3.0573, 1.83481),  # 5
    (-27.2052, 3.3233, 1.56907),
    (-6.327, 0.15, None),
    (477.429, 2.6476, 1.56907),
    (-11.447, 0.15, None),
    (75.6786, 0.5, 1.61336),  # 10
    (7.6348, 7.079, 1.43875),
    (-9.7119, 0.5, 1.63775),
    (-43.1492, 0.15, None),
    (11.9231, 5.7586, 1.43875),
    (-15.7885, 0.5, 1.63775),  # 15
    (11.1433, 4.6001, 1.43875),
    (-47.7023, 0.15, None),
    (25.852, 3.5431, 1.56907),
    (-21.4823, 0.15, None),
    (13.4193, 1.7004, 1.56907),  # 20
    (31.7782, 0.15, None),
    (3.9835, 5.1423, 1.83481),
    (1.3539, 0.5525, 1.51633),
    (INF, 0.1804, 1.51495),
    (INF, 0.17, 1.52397),  # 25
    (INF, -0.00828, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10884229B2/objective-1")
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
