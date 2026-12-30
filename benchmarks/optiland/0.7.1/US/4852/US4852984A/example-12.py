"""Telephoto lens, 10 elements, 195 mm, f/1.85. Optiland 0.7.1.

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
    (91.94, 19.0, 1.43387),  # 1
    (1406.93, 0.3, None),
    (111.54, 14.5, 1.43387),
    (1004.0, 0.3, None),
    (77.52, 13.5, 1.497),  # 5
    (332.8, 3.7, None),
    (-19575.79, 5.0, 1.72047),
    (92.31, 8.0, None),
    (40.81, 5.0, 1.58913),
    (33.46, 18.0, None),  # 10
    (-295.83, 7.0, 1.80518),
    (-92.21, 3.0, 1.52682),
    (55.91, 22.7, None),
    (-41.37, 2.5, 1.59551),
    (-122.18, 8.0, 1.618),  # 15
    (-51.25, 0.15, None),
    (108.53, 7.0, 1.618),
    (-152.01, 72.221743, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-12")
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
