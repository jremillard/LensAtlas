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
    (222.44, 15.32, 1.5168),  # 1
    (840.03, 0.41, None),
    (122.05, 9.96, 1.6204),
    (54.12, 23.91, None),
    (126.19, 8.16, 1.6204),  # 5
    (55.48, 16.74, None),
    (337.53, 47.12, 1.7552),
    (-348.17, 10.0, None),
    (319.61, 7.85, 1.8052),
    (540.45, 7.5, None),  # 10
    (255.83, 19.33, 1.805),
    (-115.44, 1.02, None),
    (-192.21, 8.19, 1.8052),
    (123.96, 12.0, None),
    (-176.22, 8.6, 1.6968),  # 15
    (-99.87, 12.5, None),
    (-189.34, 4.5, 1.8052),
    (-2018.37, 14.5, 1.7425),
    (-123.63, 0.4, None),
    (483.41, 14.0, 1.6968),  # 20
    (-292.75, 151.235864, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4449793A/embodiment-3")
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
