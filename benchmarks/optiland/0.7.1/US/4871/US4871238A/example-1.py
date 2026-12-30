"""Camera lens, 7 elements, 35 mm, f/2.8. Optiland 0.7.1.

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
    (21.59, 3.01, 1.7725),  # 1
    (265.88, 2.34, None),
    (-56.66, 2.0, 1.6668),
    (22.24, 2.81, None),
    (-74.32, 1.44, 1.58144),  # 5
    (7125.0, 2.48, 1.816),
    (-30.58, 1.49, None),
    (21.09, 2.27, 1.883),
    (365.65, 1.12, None),
    (-23.79, 1.0, 1.5927),  # 10
    (21.55, 1.15, None),
    (-33.73, 2.88, 1.6935),
    (-14.82, 24.601877, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4871238A/example-1")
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
