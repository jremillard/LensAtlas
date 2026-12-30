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
    (656.0, 12.0, 1.7106),  # 1
    (12987.0, 0.49, None),
    (111.09, 4.5, 1.5111),
    (48.47, 24.0, None),
    (112.17, 4.5, 1.5168),  # 5
    (50.24, 32.58, None),
    (157.13, 40.08, 1.7755),
    (-803.79, 14.5, None),
    (394.63, 8.3, 1.7425),
    (-126.51, 8.01, None),  # 10
    (-235.87, 10.65, 1.8052),
    (125.8, 5.0, None),
    (-250.3, 9.5, 1.6214),
    (-82.3, 0.49, None),
    (1750.7, 7.9, 1.6583),  # 15
    (-160.69, 149.947771, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4286847A/embodiment-4")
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
