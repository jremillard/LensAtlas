"""Symmetric wide-angle copying lens, 140 mm F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-714.2, 2.5, 1.584),  # 1
    (256.21, 0.6, None),
    (26.72, 6.5, 1.744),
    (45.53, 0.8, None),
    (28.4, 2.2, 1.683),  # 5
    (19.15, 3.6, None),
    (67.33, 3.2, 1.4914),
    (144.47, 4.5, None),
    (INF, 4.5, None),
    (-144.47, 3.2, 1.4914),  # 10
    (-67.33, 3.6, None),
    (-19.15, 2.2, 1.683),
    (-28.4, 0.8, None),
    (-45.53, 6.5, 1.744),
    (-26.72, 0.6, None),  # 15
    (-256.21, 2.5, 1.584),
    (714.2, 256.884, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-11")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
