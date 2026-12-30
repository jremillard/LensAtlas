"""Camera lens, 9 elements, 25.01 mm, f/1.81. Optiland 0.7.1.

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
    (149.992, 1.48, 1.57501),  # 1
    (19.155, 6.33, None),
    (31.756, 4.34, 1.83481),
    (-48.414, 0.2, None),
    (17.517, 3.08, 1.83481),  # 5
    (32.837, 1.43, None),
    (233.63, 3.55, 1.68893),
    (12.615, 3.0, None),
    (INF, 3.78, None),
    (-27.147, 3.3, 1.78472),  # 10
    (27.147, 7.61, 1.804),
    (-24.885, 0.2, None),
    (36.657, 3.34, 1.83481),
    (-124.331, 2.5, None),
    (81.208, 1.25, 1.69895),  # 15
    (17.217, 1.27, None),
    (20.924, 3.91, 1.83481),
    (117.559, 10.75, None),
    (INF, 0.75, 1.51633),
    (INF, 1.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9690072B2/example-3")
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
