"""Reading lens for a color scanner, 8 elements, 69.75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 149.194  # of the object

ROWS = [  # radius, thickness, index
    (38.42, 3.2, 1.51818),  # 1
    (13.07, 2.21, None),
    (26.55, 6.5, 1.71615),
    (100.24, 9.12, None),
    (62.1, 2.71, 1.6254),  # 5
    (16.74, 7.25, 1.49845),
    (-16.74, 0.3, None),
    (INF, 2.0, 1.54608),
    (146.61, 2.8, None),
    (21.74, 1.85, 1.61672),  # 10
    (16.41, 6.28, None),
    (-16.53, 1.36, 1.55099),
    (37.18, 3.5, 1.74794),
    (-35.61, 101.6098, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081384A/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
