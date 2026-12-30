"""Image scanning lens, six elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 229.4  # of the object

ROWS = [  # radius, thickness, index
    (15.19, 0.89, 1.54814),  # 1
    (9.29, 0.74, None),
    (10.75, 5.87, 1.618),
    (-30.87, 0.76, 1.51742),
    (15.06, 2.06, None),  # 5
    (INF, 1.92, None),
    (-24.48, 0.76, 1.48749),
    (15.48, 7.01, 1.618),
    (-9.92, 0.81, None),
    (-9.07, 0.89, 1.54814),  # 10
    (-24.64, 48.3558, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230776B2/embodiment-4")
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
