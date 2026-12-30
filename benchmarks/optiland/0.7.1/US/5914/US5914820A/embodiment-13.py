"""Zoom lens, 12 elements, 82.5 to 55 mm, f/2.97 to 2.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d25
    1: (3.0, 23.041, 13.37743),
    2: (15.766, 9.969, 13.377527),
    3: (26.707, 2.5, 13.37769),
}


def rows(d6, d11, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (862.232, 4.0, 1.62041),  # 1
        (44.14, 10.0, None),
        (-162.503, 3.0, 1.62041),
        (195.625, 0.5, None),
        (88.362, 5.0, 1.84666),  # 5
        (418.176, d6, None),
        (107.383, 5.0, 1.618),
        (-111.942, 0.5, None),
        (70.519, 3.0, 1.84666),
        (37.867, 7.0, 1.618),  # 10
        (-420.978, d11, None),
        (35.819, 6.0, 1.80518),
        (59.423, 3.0, None),
        (188.974, 3.0, 1.74),
        (36.572, 8.0, None),  # 15
        (536.386, 4.0, 1.84666),
        (53.063, 20.5, None),
        (-1063.366, 6.0, 1.62041),
        (-78.508, 0.1, None),
        (-724.743, 7.5, 1.62041),  # 20
        (-97.491, 0.1, None),
        (61.183, 8.0, 1.5168),
        (263.94, 5.0, None),
        (INF, 40.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-13")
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
