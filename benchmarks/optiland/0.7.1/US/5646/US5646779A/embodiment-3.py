"""Camera lens, 11 elements, 300.2 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (100.0816, 8.2, 1.4645),  # 1
    (12925.7, 0.1, None),
    (88.4396, 10.7, 1.49782),
    (-375.6027, 3.5, None),
    (-314.3022, 4.3, 1.75692),  # 5
    (376.0759, 29.5, None),
    (117.6603, 2.0, 1.64),
    (33.3901, 10.0, 1.49782),
    (349.1704, 9.46857, None),
    (241.3745, 6.0, 1.75692),  # 10
    (-59.9463, 1.8, 1.59319),
    (101.3219, 4.1, None),
    (-146.0549, 1.8, 1.84042),
    (62.0532, 12.09228, None),
    (223.5495, 5.0, 1.5186),  # 15
    (-60.3073, 1.6, None),
    (-43.2315, 5.5, 1.80458),
    (-325.5062, 4.4, None),
    (-2967.4938, 4.5, 1.74),
    (-56.5331, 10.0, None),  # 20
    (INF, 23.7, None),
    (INF, 2.0, 1.5168),
    (INF, 88.769, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5646779A/embodiment-3")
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
