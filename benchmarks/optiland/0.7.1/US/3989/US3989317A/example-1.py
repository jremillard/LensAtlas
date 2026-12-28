"""US3989317A/example-1: microscope objective, 4 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 0.79806

ROWS = [  # radius, thickness, index
    (4.512, 0.4897, 1.51633),  # 1
    (-0.8774, 0.1074, 1.74077),
    (-2.0655, 0.5483, None),
    (1.7969, 0.3195, 1.51633),
    (INF, 0.2623, None),  # 5
    (0.6053, 0.6376, 1.51633),
    (INF, 0.21228, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3989317A/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
