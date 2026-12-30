"""Ultraviolet warning lens with filter crystals, 120 degrees, f/0.628. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (68.072, 3.048, 1.4584),  # 1
    (23.4188, 24.2062, None),
    (-153.035, 26.543, 1.4584),
    (-36.2458, 0.508, None),
    (INF, 0.1016, 1.48),  # 5
    (INF, 7.62, 1.54),
    (INF, 0.508, None),
    (66.3194, 22.606, 1.4584),
    (-66.3194, 0.508, None),
    (32.258, 27.178, 1.51),  # 10
    (INF, 0.254, 1.3),
    (INF, 5.0038, 1.4584),
    (INF, 8.061523, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504618A/table-4")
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
