"""Camera lens, 7 elements, 36 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.36, 3.27, 1.7725),  # 1
    (125.92, 0.83, None),
    (-62.98, 1.31, 1.62588),
    (20.63, 1.94, None),
    (-40.78, 1.43, 1.57099),  # 5
    (84.88, 2.35, 1.7725),
    (-27.19, 1.77, None),
    (INF, 2.2, None),
    (19.99, 2.35, 1.834),
    (-102.15, 0.63, None),  # 10
    (-27.45, 1.47, 1.71736),
    (21.62, 1.64, None),
    (-31.01, 2.75, 1.6935),
    (-15.26, 26.73624, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830474A/example-1")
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
