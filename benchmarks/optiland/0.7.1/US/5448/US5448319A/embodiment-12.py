"""Camera lens, 3 elements, 7 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.4817, 1.0, 1.48749),  # 1
    (5.9725, 9.6315, None),
    (INF, 7.0, 1.51633),
    (INF, 1.0, None),
    (INF, 0.1, None),  # 5
    (3.5922, 1.8015, 1.84666),
    (2.5625, 0.486, None),
    (3.7333, 2.0, 1.48749),
    (-12.1472, 4.8432, None),
    (INF, 4.53, 1.54771),  # 10
    (INF, 0.8, 1.5242),
    (INF, 0.999886, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-12")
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
