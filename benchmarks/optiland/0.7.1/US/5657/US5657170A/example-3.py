"""Camera lens, 5 elements, 7.64 mm, f/3.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.38  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.3, None),  # 1
    (INF, 0.4, None),
    (7.007, 1.22, 1.7127),
    (-11.604, 0.96, None),
    (-6.376, 0.61, 1.7847),  # 5
    (6.1, 0.75, None),
    (-4.992, 2.33, 1.8042),
    (-4.588, 0.15, None),
    (11.364, 0.6, 1.84666),
    (6.791, 3.62, 1.7725),  # 10
    (-11.321, 1.0, None),
    (INF, 3.62, 1.5168),
    (INF, 2.725322, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5657170A/example-3")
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
