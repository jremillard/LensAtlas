"""Zoom lens, 13 elements, 135 to 405 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23
    1: (7.8, 60.78, 33.903, 84.560989),
    2: (58.166, 30.75, 13.567, 84.557054),
    3: (74.955, 0.72, 26.808, 84.549829),
}


def rows(d7, d12, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (142.0, 10.0, 1.49782),  # 1
        (-1659.867, 25.913, None),
        (130.0, 4.0, 1.79631),
        (80.0, 10.0, 1.5186),
        (716.103, 9.167, None),  # 5
        (-580.0, 4.0, 1.7847),
        (10405.545, d7, None),
        (-1000.0, 3.38, 1.67003),
        (62.0, 7.0, None),
        (-68.0, 3.38, 1.6935),  # 10
        (81.0, 4.72, 1.84666),
        (-451.201, d12, None),
        (195.0, 6.0, 1.5186),
        (-47.0, 3.78, 1.80384),
        (-83.885, d15, None),  # 15
        (78.0, 6.75, 1.49782),
        (-455.675, 12.5, None),
        (260.0, 4.05, 1.7552),
        (144.217, 55.35, None),
        (165.375, 5.4, 1.60717),  # 20
        (-659.505, 5.8, None),
        (-53.7, 4.05, 1.54814),
        (-106.553, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272564A/embodiment-9")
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
