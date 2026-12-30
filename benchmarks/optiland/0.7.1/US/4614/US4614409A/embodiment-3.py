"""Viewfinder, 6 elements, 25 mm. Optiland 0.7.1.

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
    (-18.18, 2.5, 1.8052),  # 1
    (-17.376, 0.75, 1.8023),
    (454.545, 12.0, None),
    (-31.466, 4.0, 1.5891),
    (-21.21, 0.2, None),  # 5
    (55.654, 1.0, 1.8052),
    (26.548, 10.0, 1.6204),
    (-48.638, 0.2, None),
    (31.25, 5.0, 1.6204),
    (109.496, 3.0, None),  # 10
    (INF, 59.8, 1.6825),
    (INF, 0.5, None),
    (INF, 5.7, 1.575),
    (INF, 1.044861, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4614409A/embodiment-3")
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
