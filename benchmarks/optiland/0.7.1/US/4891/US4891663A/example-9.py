"""Lithography lens for 248 nm, 1:10, NA 0.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 889.6611  # of the object

ROWS = [  # radius, thickness, index
    (13560.936, 8.0, 1.52113),  # 1
    (222.932, 6.85, None),
    (201.583, 8.0, 1.52113),
    (127.682, 60.0, None),
    (213.442, 24.0, 1.52113),  # 5
    (-197.092, 1.0, None),
    (109.312, 20.0, 1.52113),
    (308.248, 30.0, None),
    (79.369, 20.0, 1.52113),
    (48.75, 40.0, None),  # 10
    (-72.247, 12.0, 1.52113),
    (248.795, 55.0, None),
    (-46.898, 20.0, 1.52113),
    (-61.747, 1.0, None),
    (-416.538, 18.0, 1.52113),  # 15
    (-108.697, 1.0, None),
    (350.352, 16.5, 1.52113),
    (-246.48, 1.0, None),
    (135.104, 18.5, 1.52113),
    (1379.83, 1.0, None),  # 20
    (79.637, 20.0, 1.52113),
    (112.446, 74.9571, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4891663A/example-9")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
