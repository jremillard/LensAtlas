"""Endoscope objective, 7 elements, 1 mm, f/7.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2094, 1.7682),  # 1
    (4.3559, 0.201, None),
    (INF, 0.1675, 1.788),
    (0.5268, 0.2513, None),
    (INF, 1.5662, 1.788),  # 5
    (INF, 2.5159, 1.788),
    (-1.9079, 0.0838, None),
    (3.4045, 1.1725, 1.64),
    (-1.5067, 0.4188, 1.84666),
    (-6.3149, 0.9715, None),  # 10
    (-2.1935, 1.9598, 1.72825),
    (INF, 1.0218, 1.7725),
    (-3.2295, 1.6885, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-23")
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
