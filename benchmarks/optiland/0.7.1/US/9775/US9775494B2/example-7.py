"""Endoscope objective, 4 elements, 1 mm, f/3.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.6047, 1.883),  # 1
    (1.4045, 0.986, None),
    (INF, 0.6047, 1.51633),
    (INF, 0.0605, None),
    (INF, 3.5027, 1.8061),  # 5
    (INF, 0.0, None),
    (INF, 0.215, None),
    (4.1478, 1.3511, 1.755),
    (-4.1478, 0.0907, None),
    (INF, 0.907, 1.521),  # 10
    (INF, 0.1209, None),
    (2.4738, 1.6527, 1.58913),
    (-1.6436, 0.4535, 1.92286),
    (-16.3751, 0.6376, None),
    (INF, 0.5291, 1.51633),  # 15
    (INF, 0.0151, 1.513),
    (INF, 0.6047, 1.61062),
    (INF, -0.044701, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-7")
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
