"""Reading lens for a color scanner, 8 elements, 68.51 mm. Optiland 0.7.1.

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
DISTANCE = 147.375  # of the object

ROWS = [  # radius, thickness, index
    (57.4, 1.5, 1.51818),  # 1
    (12.48, 1.62, None),
    (19.75, 3.5, 1.71615),
    (46.22, 11.38, None),
    (92.95, 1.41, 1.6254),  # 5
    (18.43, 9.13, 1.49845),
    (-15.94, 2.75, None),
    (-146.2, 2.0, 1.61672),
    (-83.27, 3.0, None),
    (-15.83, 1.35, 1.512),  # 10
    (21.61, 4.21, 1.57098),
    (-25.62, 10.0, None),
    (219.88, 2.0, 1.54608),
    (37.88, 98.9319, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081384A/example-8")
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
