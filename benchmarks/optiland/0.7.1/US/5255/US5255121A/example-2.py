"""US5255121A/example-2: eyepiece, 7 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.12499

ROWS = [  # radius, thickness, index
    (69.0304, 6.9, 1.84666),  # 1
    (36.5646, 5.9, None),
    (-177.6991, 6.9, 1.84666),
    (-50.2481, 8.001, None),
    (INF, 14.5, None),  # 5
    (-65.5582, 2.6, 1.84666),
    (97.1595, 4.3, None),
    (327.7812, 6.7, 1.755),
    (-39.7932, 0.2, None),
    (76.7099, 5.5, 1.816),  # 10
    (-129.2774, 0.15, None),
    (25.6909, 7.8, 1.755),
    (-189.6563, 2.0, 1.84666),
    (39.6789, 19.26226, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5255121A/example-2")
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
