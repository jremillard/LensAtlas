"""Reading lens for a color scanner, 8 elements, 69.94 mm. Optiland 0.7.1.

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
DISTANCE = 147.214  # of the object

ROWS = [  # radius, thickness, index
    (40.2, 3.2, 1.51818),  # 1
    (13.43, 1.92, None),
    (29.6, 5.09, 1.71615),
    (145.83, 9.38, None),
    (INF, 2.0, 1.54608),  # 5
    (140.02, 1.0, None),
    (54.4, 1.95, 1.6254),
    (17.24, 7.55, 1.49845),
    (-17.24, 4.61, None),
    (24.95, 2.48, 1.61672),  # 10
    (17.42, 5.62, None),
    (-17.56, 1.36, 1.55099),
    (35.55, 3.3, 1.74794),
    (-39.27, 103.654, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081384A/example-2")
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
