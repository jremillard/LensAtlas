"""Projection lens, 15 elements, 42.4 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (118.829, 2.4, 1.62299),  # 1
    (37.042, 8.244, None),
    (593.025, 4.894, 1.7433),
    (-76.656, 7.627, None),
    (INF, 2.792, 1.58913),  # 5
    (33.014, 11.285, None),
    (-28.745, 2.8, 1.62299),
    (-91.622, 1.896, None),
    (-766.965, 2.0, 1.62004),
    (54.506, 0.01, None),  # 10
    (54.506, 9.187, 1.6968),
    (-44.154, 1.0, None),
    (84.903, 4.451, 1.58913),
    (-201.43, 40.443, None),
    (INF, 4.051, None),  # 15
    (-94.139, 1.8, 1.58913),
    (42.959, 4.838, None),
    (52.565, 4.131, 1.7552),
    (-1135.575, 6.53, None),
    (-162.677, 2.0, 1.6727),  # 20
    (54.801, 4.528, None),
    (61.693, 8.132, 1.45847),
    (-61.693, 7.452, None),
    (67.072, 8.602, 1.45847),
    (-67.072, 3.107, None),  # 25
    (-75.577, 2.2, 1.8061),
    (57.49, 4.209, None),
    (100.835, 7.635, 1.497),
    (-62.605, 0.394, None),
    (59.356, 7.038, 1.497),  # 30
    (-212.198, 9.845, None),
    (INF, 70.0, 1.5168),
    (INF, 3.0, None),
    (INF, 3.0, 1.50847),
    (INF, 2.8521, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345357B2/example-7")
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
