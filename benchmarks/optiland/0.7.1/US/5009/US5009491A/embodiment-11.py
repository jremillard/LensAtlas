"""Zoom lens, 10 elements, 9.75 to 28 mm, f/1.2 to 1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (34.62, 1.5, 0.1785488),
    2: (17.104, 7.658, 0.1782903),
    3: (2.0, 22.905, 0.1782912),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-89.12, 1.3, 1.72),  # 1
        (15.712, 3.1, 1.80518),
        (31.817, d3, None),
        (-544.624, 1.0, 1.80518),
        (23.604, 3.9, 1.713),  # 5
        (-47.153, 0.1, None),
        (29.755, 3.0, 1.713),
        (-89.143, d8, None),
        (INF, 1.5, None),
        (10.679, 2.6, 1.805),  # 10
        (15.476, 3.9, None),
        (-94.445, 1.5, 1.7569),
        (8.776, 2.6, None),
        (-87.603, 1.9, 1.713),
        (-18.464, 0.1, None),  # 15
        (21.281, 2.4, 1.713),
        (-26.956, 2.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-11")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
