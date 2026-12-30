"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.61 to 1.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (11.688, 2.6, 0.4446543),
    2: (6.162, 7.321, 0.4450002),
    3: (1.0, 9.599, 0.4453452),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.886, 1.2, 1.80518),  # 1
        (16.437, 1.55, None),
        (19.397, 3.8, 1.6968),
        (-99.352, d4, None),
        (-43.601, 0.9, 1.6968),  # 5
        (7.705, 1.4, None),
        (8.55, 2.5, 1.80518),
        (11.69, d8, None),
        (INF, 1.6, None),
        (-39.214, 2.1, 1.7725),  # 10
        (-13.591, 0.1, None),
        (8.543, 2.8, 1.7725),
        (-38.61, 0.7, None),
        (-17.753, 3.4, 1.80518),
        (7.121, 0.9, None),  # 15
        (17.264, 3.1, 1.78831),
        (-15.192, 1.5, None),
        (INF, 8.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-12")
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
