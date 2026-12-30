"""Reproduction lens, 8 elements, 100 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (25.434, 13.541, 1.61521),  # 1
    (-224.569, 1.648, 1.52365),
    (16.735, 1.001, None),
    (25.775, 2.355, 1.44786),
    (12.01, 4.828, 1.43497),  # 5
    (48.005, 4.945, None),
    (-48.954, 5.534, 1.43497),
    (-11.728, 1.707, 1.44786),
    (-25.993, 1.001, None),
    (-17.83, 1.707, 1.52365),  # 10
    (227.977, 13.423, 1.61521),
    (-25.484, 123.0119, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3941457A/example-4")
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
