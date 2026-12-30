"""Camera lens, 10 elements, 84.92 mm, f/1.44. Optiland 0.7.1.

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
    (79.301, 8.985, 1.497),  # 1
    (-607.483, 0.1, None),
    (53.731, 8.548, 1.497),
    (276.272, 0.1, None),
    (40.339, 8.033, 1.8042),  # 5
    (111.986, 1.316, None),
    (209.77, 2.5, 1.74077),
    (30.625, 8.913, None),
    (-370.138, 5.489, 1.84666),
    (-54.697, 1.5, 1.744),  # 10
    (37.017, 16.408, None),
    (INF, 3.415, None),
    (170.703, 1.5, 1.69895),
    (32.261, 6.573, 1.8042),
    (-66.396, 5.648, None),  # 15
    (29.005, 2.721, 1.7725),
    (34.639, 3.884, None),
    (-92.602, 3.0, 1.72825),
    (-291.589, 17.656, None),
    (INF, 2.8, 1.5168),  # 20
    (INF, 0.522, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498063B2/embodiment-4")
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
