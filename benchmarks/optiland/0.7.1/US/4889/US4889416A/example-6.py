"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (29.029, 14.7244),
    2: (5.572, 19.72772),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (68.489, 1.5, 1.84666),  # 1
        (20.79, 4.513, None),
        (22.816, 3.22, 1.84666),
        (252.206, 0.613, None),
        (-133.762, 2.3, 1.7725),  # 5
        (39.685, d6, None),
        (603.718, 1.5, 1.84666),
        (46.8, 2.612, 1.7725),
        (-71.751, 0.371, None),
        (35.386, 2.189, 1.834),  # 10
        (86.982, 0.2, None),
        (15.871, 6.209, 1.804),
        (84.161, 1.72, None),
        (551.413, 1.4, 1.84666),
        (15.372, 2.032, None),  # 15
        (28.677, 1.4, 1.7552),
        (12.092, 2.858, None),
        (20.595, 3.196, 1.8061),
        (-26.817, 0.319, None),
        (-20.339, 2.0, 1.62004),  # 20
        (-54.761, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889416A/example-6")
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
print(json.dumps(out))
