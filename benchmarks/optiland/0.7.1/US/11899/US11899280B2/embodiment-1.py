"""Camera lens, 9 elements, 35 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (25.641, 2.82, 1.8081),  # 1
    (42.407, 0.2, None),
    (17.806, 6.27, 1.497),
    (1633.777, 0.243, None),
    (119.959, 2.0, 1.6134),  # 5
    (11.434, 4.66, None),
    (INF, 4.78, None),
    (-13.365, 1.5, 1.8548),
    (58.53, 6.0, 1.497),
    (-17.008, 1.329, None),  # 10
    (61.353, 5.2, 1.9053),
    (-36.177, 1.797, None),
    (19.74, 8.35, 1.497),
    (-16.759, 2.0, 1.5174),
    (14.063, 3.396, None),  # 15
    (47.525, 5.88, 1.762),
    (-195.809, 15.164, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11899280B2/embodiment-1")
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
