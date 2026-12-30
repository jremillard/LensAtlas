"""Camera lens, 5 elements, 6.83 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.34  # no value depends on it

ROWS = [  # radius, thickness, index
    (-329.68, 1.5, 1.713),  # 1
    (9.26, 10.9, None),
    (-116.45, 3.68, 1.713),
    (-14.0, 10.24, None),
    (INF, 1.75, None),  # 5
    (5.03, 2.6, 1.6935),
    (-4.23, 1.52, 1.78179),
    (4.23, 0.6, None),
    (16.98, 1.86, 1.5168),
    (-6.36, 1.03, None),  # 10
    (INF, 3.56, 1.5443),
    (INF, 3.0, None),
    (INF, 0.76, 1.53338),
    (INF, 1.315226, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703726A/example-3")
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
