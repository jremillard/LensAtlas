"""US3902791A/table-ii: microscope objective, 6 elements, 4.58 mm, NA 0.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.0456

ROWS = [  # radius, thickness, index
    (16.51, 3.0, 1.54804),  # 1
    (-7.416, 1.5, 1.80784),
    (58.806, 8.66, None),
    (12.37, 3.5, 1.71687),
    (-5.99, 1.5, 1.80491),  # 5
    (79.707, 0.1, None),
    (6.707, 2.0, 1.78833),
    (36.05, 0.25, None),
    (3.885, 4.0, 1.78833),
    (2.424, 0.6607, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3902791A/table-ii")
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
