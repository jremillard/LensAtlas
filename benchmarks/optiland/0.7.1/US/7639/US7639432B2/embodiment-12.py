"""Camera lens, 5 elements, 3.258 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.16  # no value depends on it

ROWS = [  # radius, thickness, index
    (6.5564, 0.8, 1.83481),  # 1
    (2.6051, 3.55, None),
    (-98.26, 1.79, 1.83481),
    (-18.956, 2.6, None),
    (INF, 0.1, None),  # 5
    (16.1605, 2.2, 1.7725),
    (-6.7361, 0.2, None),
    (5.5592, 2.91, 1.58313),
    (-4.0, 0.8, 1.84666),
    (18.2799, 0.5, None),  # 10
    (INF, 0.5, 1.5168),
    (INF, 2.648, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7639432B2/embodiment-12")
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
