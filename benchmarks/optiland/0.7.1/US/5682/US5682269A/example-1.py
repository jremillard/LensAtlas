"""Camera lens, 6 elements, 5.75 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.3, 1.0, 1.60311),  # 1
    (2.91, 2.54, None),
    (-22.5, 1.5, 1.6968),
    (-5.32, 1.05, None),
    (INF, 1.86, None),  # 5
    (-14.51, 2.0, 1.6968),
    (-6.6, 1.82, None),
    (6.1, 1.5, 1.84666),
    (4.36, 0.51, None),
    (37.44, 0.5, 1.84666),  # 10
    (4.81, 3.0, 1.7725),
    (-8.07, 1.0, None),
    (INF, 4.5, 1.51633),
    (INF, 1.911691, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5682269A/example-1")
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
