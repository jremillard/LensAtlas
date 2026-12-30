"""Camera lens, 10 elements, 85.01 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (60.561, 10.986, 1.618),  # 1
    (-592.244, 0.1, None),
    (47.31, 7.463, 1.8042),
    (122.837, 2.314, None),
    (991.103, 4.142, 1.69895),  # 5
    (30.284, 0.988, None),
    (32.912, 8.768, 1.497),
    (238.182, 3.925, None),
    (-402.507, 4.086, 1.84666),
    (-58.134, 1.5, 1.744),  # 10
    (32.003, 14.065, None),
    (INF, 8.783, None),
    (93.377, 1.5, 1.69895),
    (45.475, 6.079, 1.8042),
    (-64.139, 6.131, None),  # 15
    (32.411, 3.061, 1.7725),
    (49.321, 1.911, None),
    (-2041.322, 1.3, 1.72825),
    (48.072, 19.447, None),
    (INF, 2.8, 1.5168),  # 20
    (INF, 0.522, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498063B2/embodiment-1")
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
