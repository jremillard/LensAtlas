"""Lithography lens, 1:1, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (110.0, 1.3, 1.54695),  # 1
    (37.0, 0.5, None),
    (37.5, 7.0, 1.5072),
    (-390.0, 0.1, None),
    (40.15, 5.3, 1.5072),  # 5
    (440.0, 0.1, None),
    (41.2, 7.5, 1.58258),
    (150.0, 5.0, None),
    (270.0, 7.0, 1.54695),
    (19.25, 20.8, None),  # 10
    (-19.25, 7.0, 1.54695),
    (-270.0, 5.0, None),
    (-150.0, 7.5, 1.58258),
    (-41.2, 0.1, None),
    (-440.0, 5.3, 1.5072),  # 15
    (-40.15, 0.1, None),
    (390.0, 7.0, 1.5072),
    (-37.5, 0.5, None),
    (-37.0, 1.3, 1.54695),
    (-110.0, 108.867, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5159496A/embodiment-8")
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
