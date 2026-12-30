"""Telephoto lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (67.5238, 8.0005, 1.497),  # 1
    (-341.5027, 0.2021, None),
    (42.0768, 6.4008, 1.497),
    (188.8117, 2.2019, None),
    (283.5226, 3.2018, 1.64769),  # 5
    (48.4993, 14.0014, None),
    (30.054, 4.8014, 1.72),
    (42.1419, 2.8022, None),
    (21.1592, 2.0, 1.54072),
    (16.0385, 6.3999, None),  # 10
    (-69.5224, 1.6014, 1.51454),
    (23.8321, 3.2, 1.713),
    (33.1194, 12.4018, None),
    (72.6487, 1.6006, 1.70154),
    (34.1003, 3.2, 1.6935),  # 15
    (-72.2298, 35.799697, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4527868A/embodiment-2")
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
