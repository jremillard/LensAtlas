"""Camera lens, 7 elements, 51 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (103.718, 2.7, 1.741),  # 1
    (-443.815, 0.15, None),
    (14.829, 3.25, 1.81554),
    (38.488, 0.7, None),
    (62.657, 1.2, 1.6727),  # 5
    (12.139, 4.057, None),
    (INF, 3.2, None),
    (-12.68, 2.15, 1.8335),
    (-15.782, 0.15, None),
    (-109.678, 2.4, 1.6968),  # 10
    (-23.526, 1.0, None),
    (612.119, 1.0, 1.72),
    (-122.054, 1.0, 1.74),
    (367.238, 38.002203, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-6")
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
