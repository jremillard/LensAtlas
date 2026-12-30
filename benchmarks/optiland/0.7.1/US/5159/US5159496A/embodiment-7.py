"""Lithography lens, 1:1, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (123.6, 1.4, 1.54695),  # 1
    (42.94, 5.9, 1.5072),
    (-505.88, 0.1, None),
    (39.41, 4.77, 1.5072),
    (149.4, 0.1, None),  # 5
    (39.06, 10.0, 1.58258),
    (105.88, 10.0, 1.54695),
    (19.41, 23.52, None),
    (-19.41, 10.0, 1.54695),
    (-105.88, 10.0, 1.58258),  # 10
    (-39.06, 0.1, None),
    (-149.4, 4.77, 1.5072),
    (-39.41, 0.1, None),
    (505.88, 5.9, 1.5072),
    (-42.94, 1.4, 1.54695),  # 15
    (-123.6, 120.442, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5159496A/embodiment-7")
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
