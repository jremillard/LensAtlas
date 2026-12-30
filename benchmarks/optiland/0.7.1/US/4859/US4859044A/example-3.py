"""Copying lens, 6 elements, 99.985 mm, f/5. Optiland 0.7.1.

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
    (30.833, 4.861, 1.744),  # 1
    (134.634, 3.152, None),
    (138.334, 2.222, 1.64769),
    (22.276, 2.406, None),
    (31.524, 2.883, 1.72),  # 5
    (50.061, 1.352, None),
    (-50.061, 2.883, 1.72),
    (-31.524, 2.406, None),
    (-22.276, 2.222, 1.64769),
    (-138.334, 3.152, None),  # 10
    (-134.634, 4.861, 1.744),
    (-30.833, 184.439, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4859044A/example-3")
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
