"""Camera lens, 7 elements, 85.62 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (128.943, 4.0, 1.51633),  # 1
    (48.486, 25.31, None),
    (93.697, 7.04, 1.69895),
    (-287.518, 0.2, None),
    (172.051, 2.6, 1.62299),  # 5
    (31.858, 33.0, None),
    (INF, 23.1, None),
    (48.398, 5.0, 1.51633),
    (77.616, 13.29, None),
    (-189.563, 2.3, 1.8061),  # 10
    (56.755, 10.6, 1.48749),
    (-56.755, 0.2, None),
    (256.353, 6.86, 1.48749),
    (-73.672, 181.456771, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303088A/example-4")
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
