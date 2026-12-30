"""Stereo endoscope that splits the light behind the relay lenses, second embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.31  # no value depends on it
DISTANCE = 40.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.51633),  # 1
    (INF, 0.3, None),
    (INF, 1.5, 1.72916),
    (4.456, 2.5, None),
    (INF, 22.02, 1.883),  # 5
    (INF, 5.39, 1.883),
    (-10.399, 1.02, None),
    (-8.619, 2.0, 1.62004),
    (INF, 3.5, 1.788),
    (-14.168, 2.28, None),  # 10
    (24.181, 6.14, 1.51633),
    (-11.747, 3.0, 1.78472),
    (INF, 8.65, None),
    (38.289, 3.0, 1.59551),
    (11.422, 6.0, 1.51633),  # 15
    (-19.272, 10.0, None),
    (17.756, 32.5, 1.51633),
    (-9.403, 1.5, 1.801),
    (-18.636, 0.5, None),
    (36.09, 2.0, 1.72916),  # 20
    (INF, 22.0, 1.51633),
    (INF, 2.0, 1.72916),
    (-36.09, 0.5, None),
    (18.636, 1.5, 1.801),
    (9.403, 32.5, 1.51633),  # 25
    (-17.756, 10.0, None),
    (17.756, 32.5, 1.51633),
    (-9.403, 1.5, 1.801),
    (-18.636, 0.5, None),
    (36.09, 2.0, 1.72916),  # 30
    (INF, 22.0, 1.51633),
    (INF, 2.0, 1.72916),
    (-36.09, 0.5, None),
    (18.636, 1.5, 1.801),
    (9.403, 32.5, 1.51633),  # 35
    (-17.756, 20.95, None),
    (51.24, 4.9, 1.72916),
    (-30.808, 0.35, None),
    (15.166, 4.93, 1.617),
    (47.26, 1.65, 1.5927),  # 40
    (10.61, 7.0, None),
    (-8.871, 2.07, 1.7552),
    (-42.795, 7.38, 1.6968),
    (-13.948, 0.48, None),
    (INF, 4.7, 1.804),  # 45
    (-45.751, 8.66, None),
    (INF, 31.26, None),
    (47.104, 3.5, 1.51633),
    (-22.015, 1.5, 1.78472),
    (-48.137, 1.0, None),  # 50
    (79.158, 3.0, 1.5725),
    (-79.158, 32.174, None),  # 52
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861987A/table-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
