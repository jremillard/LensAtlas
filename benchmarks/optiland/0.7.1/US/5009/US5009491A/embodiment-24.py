"""Zoom lens, 12 elements, 9.75 to 28 mm, f/0.97 to 1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (29.676, 1.5, 0.1249246),
    2: (15.029, 9.5423, 0.1248609),
    3: (2.4, 29.455, 0.1249284),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (269.288, 1.2, 1.7725),  # 1
        (63.861, 1.6, None),
        (-77.711, 1.2, 1.7725),
        (20.9, 2.7, 1.84666),
        (61.37, d5, None),  # 5
        (130.971, 1.1, 1.84666),
        (38.403, 4.1, 1.7725),
        (-43.427, 0.1, None),
        (34.696, 3.9, 1.7725),
        (-53.379, 1.1, 1.84666),  # 10
        (266.282, d11, None),
        (INF, 1.5, None),
        (10.895, 5.0, 1.7725),
        (11.678, 2.9, None),
        (-41.199, 1.6, 1.7569),  # 15
        (10.002, 2.1, None),
        (-96.161, 1.9, 1.7725),
        (-16.345, 0.1, None),
        (14.663, 3.1, 1.7725),
        (-32.645, 1.0, None),  # 20
        (INF, 8.5, 1.45851),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-24")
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
