"""Slender rigid endoscope with few lenses, objective and relays, field 60 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.41  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.8, 1.8061),  # 1
    (5.1239, 80.2734, None),
    (46.7013, 1.5, 1.51633),
    (INF, 1.5, 1.51633),
    (-46.7013, 85.1824, None),  # 5
    (45.0033, 3.0, 1.51633),
    (-45.0033, 7.0, None),
    (INF, 77.6197, None),
    (68.6864, 3.0, 1.58913),
    (-11.2095, 1.0, 1.76182),  # 10
    (-23.7341, 79.1246, None),
    (INF, 20.1878, None),
    (21.8541, 3.0, 1.51633),
    (-21.8541, 19.202, None),
    (INF, 1.0, 1.51633),  # 15
    (INF, 3.1818, None),
    (13.71, 1.37, 1.72),
    (-13.71, 1.0, 1.78472),
    (INF, 6.6282, None),
    (-6.812, 1.5, 1.84666),  # 20
    (-3.705, 0.8, 1.62374),
    (8.719, 4.526, None),
    (18.929, 2.76, 1.62041),
    (-13.442, 0.2, None),
    (9.197, 4.71, 1.51633),  # 25
    (-9.197, 0.8, 1.85026),
    (23.081, 3.596, None),
    (INF, 1.0, 1.51633),
    (INF, 14.1, None),
    (INF, 0.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5632718A/embodiment-5")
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
out["image_distance_1"] = None  # this program cannot calculate it
out["image_distance_2"] = None  # this program cannot calculate it
out["image_distance_3"] = None  # this program cannot calculate it
print(json.dumps(out))
