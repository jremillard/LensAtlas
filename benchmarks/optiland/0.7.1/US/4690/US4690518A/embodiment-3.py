"""Wide angle copying lens, symmetric, 0.5 to 2 times. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (19.101, 4.858, 1.64),  # 1
    (31.492, 0.245, None),
    (18.009, 1.759, 1.72825),
    (13.455, 6.315, None),
    (-351.554, 1.4, 1.49831),  # 5
    (-233.683, 4.286, None),
    (233.683, 1.4, 1.49831),
    (351.554, 6.315, None),
    (-13.455, 1.759, 1.72825),
    (-18.009, 0.245, None),  # 10
    (-31.492, 4.858, 1.64),
    (-19.101, 80.97955, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690518A/embodiment-3")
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
