"""Camera lens, 9 elements, 85.01 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (62.349, 10.724, 1.618),  # 1
    (-608.043, 0.1, None),
    (46.634, 7.814, 1.8042),
    (131.372, 3.844, None),
    (1333.947, 2.5, 1.69895),  # 5
    (29.228, 1.033, None),
    (31.934, 8.971, 1.497),
    (379.949, 3.293, None),
    (-2627.945, 1.5, 1.6968),
    (35.241, 13.842, None),  # 10
    (INF, 3.914, None),
    (-106.24, 1.5, 1.54814),
    (65.301, 6.444, None),
    (53.682, 5.186, 1.834),
    (-69.758, 9.302, None),  # 15
    (52.744, 4.5, 1.8042),
    (-145.715, 1.587, None),
    (-57.992, 1.3, 1.84666),
    (100.508, 18.613, None),
    (INF, 2.8, 1.5168),  # 20
    (INF, 0.517, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498063B2/embodiment-3")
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
