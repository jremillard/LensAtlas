"""Camera lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    (-4488.98, 13.5, 1.6935),  # 1
    (-759.55, 0.42, None),
    (132.45, 4.0, 1.5213),
    (48.88, 12.0, None),
    (101.16, 4.0, 1.5182),  # 5
    (46.6, 23.22, None),
    (86.11, 40.0, 1.762),
    (-309.71, 10.97, None),
    (-333.34, 7.0, 1.7495),
    (-93.53, 8.6, None),  # 10
    (-78.73, 10.65, 1.8052),
    (166.05, 3.5, None),
    (-230.47, 6.5, 1.7725),
    (-61.73, 0.42, None),
    (1940.2, 5.4, 1.6935),  # 15
    (-168.51, 129.350937, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258985A/embodiment-1")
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
