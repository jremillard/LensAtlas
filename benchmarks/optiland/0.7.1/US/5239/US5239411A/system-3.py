"""Large eyepiece for both eyes in a night-vision periscope, f 40 mm, f/0.42, system 3. Optiland 0.7.1.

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
    (81.226, 31.474, 1.5168),  # 1
    (-86.352, 3.4, 1.80518),
    (1147.7, 0.716, None),
    (92.924, 15.066, 1.80518),
    (-709.581, 0.689, None),  # 5
    (INF, 42.43, 1.80518),
    (INF, 0.464, None),
    (29.013, 18.487, 1.80318),
    (-164.431, 16.079, 1.84666),
    (INF, 1.8, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5239411A/system-3")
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
