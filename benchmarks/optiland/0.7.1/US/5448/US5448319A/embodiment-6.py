"""Camera lens, 4 elements, 7 mm, f/5.6. Optiland 0.7.1.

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
    (10.1431, 1.0, 1.6968),  # 1
    (3.2041, 1.2, None),
    (INF, 6.7, 1.8061),
    (INF, 0.2, None),
    (INF, 0.538, None),  # 5
    (-31.7676, 4.3104, 1.6968),
    (-6.6614, 2.7256, None),
    (14.1829, 3.9936, 1.497),
    (-6.7283, 1.4879, 1.84666),
    (-13.2892, 5.533, None),  # 10
    (INF, 1.6, 1.51633),
    (INF, 4.4, 1.54771),
    (INF, 0.6, None),
    (INF, 1.31, 1.48749),
    (INF, 1.000019, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-6")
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
