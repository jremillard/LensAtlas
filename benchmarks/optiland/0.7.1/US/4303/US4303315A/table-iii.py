"""Wide angle lens, 6 elements, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (132.09, 2.75, 1.607),  # 1
    (14.487, 6.18, None),
    (28.138, 2.82, 1.804),
    (616.422, 7.27, None),
    (48.374, 6.0, 1.691),  # 5
    (-28.978, 3.99, None),
    (-20.131, 2.2, 1.785),
    (50.479, 1.73, None),
    (-22.131, 1.91, 1.804),
    (-15.529, 0.2, None),  # 10
    (920.951, 1.96, 1.804),
    (-41.861, 39.52519, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4303315A/table-iii")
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
