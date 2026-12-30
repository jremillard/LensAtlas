"""Zoom lens, 22 elements, 51.5 to 145.545 mm, f/2.82 to 2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d15, d20
    1: (2.490146, 6.583462, 20.275034, 22.905358),
    2: (18.310982, 6.826902, 15.860953, 11.255163),
    3: (34.131818, 13.651683, 3.466547, 1.003952),
}


def rows(d7, d13, d15, d20):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (134.781, 1.78, 1.71736),  # 1
        (57.207, 6.67, 1.497),
        (239.388, 0.1, None),
        (76.561, 6.0, 1.497),
        (736.955, 0.1, None),  # 5
        (76.561, 5.83, 1.497),
        (1000.0, d7, None),
        (-390.304, 4.5, 1.90366),
        (-45.198, 1.5, 1.7433),
        (49.382, 2.92, None),  # 10
        (-126.339, 1.0, 1.7725),
        (28.731, 4.59, 1.84666),
        (1000.0, d13, None),
        (-43.961, 1.0, 1.7725),
        (155.003, d15, None),  # 15
        (INF, 3.0, 1.7725),
        (-89.46, 0.1, None),
        (94.944, 6.01, 1.63854),
        (-34.288, 1.0, 1.84666),
        (-106.292, d20, None),  # 20
        (INF, 2.0, None),
        (35.472, 4.74, 1.497),
        (-272.939, 0.1, None),
        (41.304, 3.5, 1.7725),
        (55.141, 5.419, None),  # 25
        (101.31, 4.19, 1.80518),
        (-43.463, 0.8, 1.6398),
        (54.237, 3.0, None),
        (-97.589, 0.8, 1.70154),
        (33.044, 3.189, None),  # 30
        (73.896, 3.17, 1.54814),
        (-73.896, 0.1, None),
        (151.117, 5.8, 1.497),
        (-21.941, 1.0, 1.84666),
        (-223.019, 5.213, None),  # 35
        (58.302, 4.28, 1.84666),
        (-58.302, 0.84, None),
        (-39.223, 1.28, 1.7725),
        (500.0, 29.225, None),
        (INF, 2.0, 1.5168),  # 40
        (INF, 1.0, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9411138B2/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
