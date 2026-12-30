"""Camera lens, 13 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (-0.5729, 0.0121, 1.6935),  # 1
    (0.5165, 0.0243, 1.72151),
    (1.9879, 0.0126, None),
    (-1.5181, 0.0121, 1.6935),
    (1.8216, 0.0134, None),  # 5
    (1.0557, 0.0267, 1.80518),
    (3.6837, 0.1245, None),
    (-2.1033, 0.0389, 1.48749),
    (-0.4572, 0.0202, None),
    (1.2422, 0.0146, 1.72151),  # 10
    (0.4126, 0.0144, None),
    (0.4373, 0.0462, 1.6935),
    (INF, 0.0292, None),
    (0.3011, 0.0512, 1.48749),
    (-5.2238, 0.0025, None),  # 15
    (0.2964, 0.0379, 1.48749),
    (1.04, 0.0406, None),
    (-5.5206, 0.0162, 1.7859),
    (0.195, 0.0358, 1.47069),
    (0.559, 0.4193, None),  # 20
    (-0.1668, 0.0115, 1.713),
    (-1.1098, 0.0271, None),
    (3.897, 0.0427, 1.5927),
    (-0.2639, 0.353467, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3953106A/table-1")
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
