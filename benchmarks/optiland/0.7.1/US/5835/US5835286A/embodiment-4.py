"""Camera lens, 8 elements, 54.999 mm, f/1.43. Optiland 0.7.1.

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
    (44.6506, 5.7896, 1.7865),  # 1
    (140.5434, 0.1705, None),
    (28.9105, 5.4255, 1.72916),
    (51.5275, 1.8949, None),
    (111.5667, 2.0, 1.68893),  # 5
    (20.9459, 7.0373, None),
    (INF, 5.0799, None),
    (-30.2712, 2.573, 1.60323),
    (-290.1994, 4.9666, 1.713),
    (-42.2289, 0.84527, None),  # 10
    (33.6138, 7.6346, 1.497),
    (-83.5858, 9.7135, None),
    (97.2164, 7.395, 1.51633),
    (-287.1247, 11.4744, None),
    (-21.7685, 2.0, 1.58267),  # 15
    (-62.2163, 7.019946, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-4")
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
