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
    (352.64, 9.0, 1.6935),  # 1
    (1536.17, 0.49, None),
    (96.41, 4.0, 1.5168),
    (40.32, 22.0, None),
    (128.57, 4.0, 1.5168),  # 5
    (53.4, 23.3, None),
    (112.64, 37.0, 1.7755),
    (663.73, 10.0, None),
    (1884.56, 7.97, 1.7495),
    (-105.59, 8.6, None),  # 10
    (-160.09, 8.65, 1.8052),
    (161.28, 5.0, None),
    (-326.02, 8.3, 1.6214),
    (-73.9, 0.49, None),
    (-2270.49, 7.7, 1.6583),  # 15
    (-127.24, 149.492326, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4286847A/embodiment-1")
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
