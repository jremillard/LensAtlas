"""Telephoto lens with image stabilizer, 12 elements, 157 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d15, d25
    1: (15.085, 49.801),
    2: (0.015, 64.8702),
}


def rows(d15, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (74.108, 7.405, 1.4931),  # 1
        (1051.381, 0.235, None),
        (43.366, 8.093, 1.4931),
        (94.712, 0.267, None),
        (42.607, 6.159, 1.72),  # 5
        (69.635, 1.538, None),
        (90.496, 4.338, 1.721),
        (27.202, 20.823, None),
        (INF, 1.4, None),
        (226.362, 3.237, 1.7552),  # 10
        (-45.184, 2.428, 1.7106),
        (80.473, 5.568, None),
        (-166.348, 2.428, 1.58144),
        (60.769, 8.888, None),
        (INF, d15, None),  # 15
        (57.24, 7.271, 1.48749),
        (-61.712, 0.47, None),
        (146.306, 2.874, 1.8205),
        (-1705.001, 6.401, None),
        (-38.081, 2.128, 1.8205),  # 20
        (-158.895, 10.712, None),
        (328.386, 2.471, 1.71736),
        (102.985, 3.885, None),
        (-221.097, 4.976, 1.6968),
        (-40.486, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-15")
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
print(json.dumps(out))
