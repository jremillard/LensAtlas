"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (386.19, 13.01, 1.6935),  # 1
    (1459.88, 0.4, None),
    (112.05, 7.91, 1.5182),
    (51.65, 25.77, None),
    (119.59, 6.83, 1.5168),  # 5
    (55.44, 18.44, None),
    (496.55, 48.7, 1.8052),
    (-673.5, 10.5, None),
    (380.44, 9.0, 1.8074),
    (784.82, 11.46, None),  # 10
    (206.07, 19.1, 1.7856),
    (-124.13, 1.0, None),
    (-185.94, 8.11, 1.8052),
    (130.51, 9.92, None),
    (-224.87, 8.6, 1.6968),  # 15
    (-110.37, 0.4, None),
    (-380.62, 4.5, 1.8052),
    (3855.2, 12.44, 1.7725),
    (-148.84, 0.4, None),
    (2078.92, 9.7, 1.6968),  # 20
    (-300.36, 151.228662, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4382662A/embodiment-5")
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
