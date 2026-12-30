"""Camera lens, 9 elements, 25 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (150.0, 1.4, 1.60342),  # 1
    (17.575, 5.62, None),
    (26.712, 4.39, 1.83481),
    (-47.19, 0.2, None),
    (16.624, 4.21, 1.834),  # 5
    (26.327, 1.58, None),
    (992.053, 1.0, 1.69895),
    (12.801, 3.0, None),
    (INF, 5.51, None),
    (-26.208, 1.2, 1.69895),  # 10
    (21.482, 6.22, 1.59522),
    (-22.079, 0.2, None),
    (38.009, 4.0, 1.788),
    (-48.372, 3.3, None),
    (34.135, 1.59, 1.60342),  # 15
    (14.848, 0.69, None),
    (18.204, 3.26, 1.788),
    (42.236, 10.87, None),
    (INF, 0.75, 1.51633),
    (INF, 1.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9690072B2/example-4")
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
