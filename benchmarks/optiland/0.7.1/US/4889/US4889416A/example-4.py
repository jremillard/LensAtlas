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
    1: (19.474, 14.87961),
    2: (3.592, 21.26263),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (53.144, 1.5, 1.834),  # 1
        (17.58, 4.861, None),
        (20.895, 2.165, 1.84666),
        (46.475, 1.126, None),
        (-114.97, 2.3, 1.7725),  # 5
        (77.571, d6, None),
        (417.998, 1.5, 1.84666),
        (37.7, 2.894, 1.7725),
        (-65.139, 0.525, None),
        (34.108, 2.128, 1.834),  # 10
        (80.389, 0.2, None),
        (16.021, 5.408, 1.804),
        (91.61, 1.701, None),
        (227.605, 1.4, 1.84666),
        (19.064, 2.687, None),  # 15
        (26.175, 1.4, 1.7552),
        (11.092, 3.554, None),
        (19.235, 3.013, 1.8061),
        (-56.231, 0.879, None),
        (-17.885, 2.0, 1.62004),  # 20
        (-27.619, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889416A/example-4")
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
