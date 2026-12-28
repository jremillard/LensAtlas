"""US10330908B2/objective-3: microscope objective, 12 elements, 17.997 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 21.5964

ROWS = [  # radius, thickness, index
    (28.1744, 25.052, 1.883),  # 1
    (22.0945, 2.266, None),
    (-37.763, 2.0, 1.48749),
    (11.9898, 6.627, None),
    (-10.2741, 2.3, 1.738),  # 5
    (-29.0327, 3.81, 1.804),
    (-15.842, 0.3, None),
    (43.9177, 3.721, 1.63775),
    (37.5691, 6.945, 1.56907),
    (-26.9399, 0.3, None),  # 10
    (115.6453, 5.417, 1.43875),
    (-23.653, 3.5, 1.63775),
    (23.8246, 5.173, 1.497),
    (-69.1963, 0.3, None),
    (40.477, 3.75, 1.63775),  # 15
    (14.2275, 5.916, 1.56907),
    (271.2603, 0.5, None),
    (19.2098, 5.701, 1.883),
    (INF, 20.0, 1.55),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10330908B2/objective-3")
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
out["fg1"] = value(build(ROWS[7:18]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:7]).paraxial.f2())
print(json.dumps(out))
