"""Tele extender behind the lens, 9 elements, 2.03 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -48.99  # of the object

ROWS = [  # radius, thickness, index
    (56.341, 1.6, 1.7725),  # 1
    (26.3, 2.39, None),
    (59.137, 4.91, 1.62004),
    (-53.658, 3.15, None),
    (-66.605, 1.2, 1.816),  # 5
    (69.186, 2.24, None),
    (36.88, 8.2, 1.5927),
    (-23.182, 1.2, 1.816),
    (73.242, 3.26, None),
    (85.639, 5.0, 1.48749),  # 10
    (-905.768, 2.0, 2.34161),
    (307.862, 5.3, None),
    (-133.122, 6.09, 1.51742),
    (-26.459, 0.2, None),
    (-86.749, 1.55, 1.8061),  # 15
    (-503.198, 58.80803, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223436B2/example-8")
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
out["m"] = magnification(lens)
print(json.dumps(out))
