"""Endoscope objective, 9 elements, 1 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.49, 1.88815),  # 1
    (1.6876, 1.42, None),
    (INF, 0.56, 1.523),
    (INF, 0.34, None),
    (-8.2416, 0.7, 1.88815),  # 5
    (1.999, 2.02, 1.85504),
    (INF, 0.46, None),
    (1.999, 0.88, 1.48915),
    (2.107, 1.63, None),
    (INF, 0.07, None),  # 10
    (3.9026, 1.09, 1.65222),
    (-1.588, 0.42, 2.01169),
    (-7.6482, 0.04, None),
    (INF, 0.15, 2.31649),
    (INF, 0.15, 1.51825),  # 15
    (INF, 0.03, None),
    (INF, 0.7, 1.70442),
    (-2.9908, 0.03, None),
    (17.82, 0.94, 1.48915),
    (-2.3806, 0.42, 1.93429),  # 20
    (-5.0866, 4.56, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11857158B2/example-2")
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
