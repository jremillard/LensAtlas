"""Camera lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (7518.8, 13.5, 1.6935),  # 1
    (-1494.77, 0.52, None),
    (117.92, 6.0, 1.511),
    (54.21, 12.0, None),
    (115.0, 6.0, 1.5111),  # 5
    (52.66, 30.72, None),
    (112.26, 14.0, 1.762),
    (694.93, 4.0, None),
    (1254.71, 22.0, 1.762),
    (-217.3, 14.5, None),  # 10
    (-427.72, 10.97, 1.7495),
    (-89.36, 8.6, None),
    (-74.06, 10.65, 1.8052),
    (192.94, 7.0, None),
    (-233.15, 11.5, 1.7725),  # 15
    (-75.97, 0.52, None),
    (1956.95, 12.5, 1.6968),
    (-141.52, 128.9414, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258985A/embodiment-4")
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
