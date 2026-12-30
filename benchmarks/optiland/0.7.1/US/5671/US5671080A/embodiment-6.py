"""Camera lens, 6 elements, 24 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 5.3, None),  # 1
    (11.6823, 2.6, 1.788),
    (-11.6823, 0.8, 1.53256),
    (11.6823, 3.5549, None),
    (-5.7029, 0.8, 1.834),  # 5
    (33.6828, 0.3567, None),
    (20.3321, 4.5, 1.60311),
    (-7.594, 0.15, None),
    (66.2901, 3.0, 1.6727),
    (-10.8699, 0.46, None),  # 10
    (-8.4215, 0.9, 1.84666),
    (-16.5513, 2.0, None),
    (INF, 4.63, 1.54771),
    (INF, 2.1, 1.5242),
    (INF, 8.0, 1.51633),  # 15
    (INF, 5.0, None),
    (INF, 0.75, 1.48749),
    (INF, 1.400574, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5671080A/embodiment-6")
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
