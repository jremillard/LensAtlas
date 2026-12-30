"""Large eyepiece for both eyes in a night-vision periscope, f 40 mm, f/0.42, system 4. Optiland 0.7.1.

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
    (151.561, 24.97, 1.5168),  # 1
    (-77.005, 3.394, 1.80518),
    (-352.297, 0.578, None),
    (70.928, 19.747, 1.85026),
    (1192.327, 1.685, None),  # 5
    (INF, 42.456, 1.80518),
    (INF, 0.493, None),
    (30.91, 18.571, 1.80318),
    (-42.799, 14.258, 1.84666),
    (INF, 1.729, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5239411A/system-4")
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
out["f20"] = focal_length(lens)
print(json.dumps(out))
