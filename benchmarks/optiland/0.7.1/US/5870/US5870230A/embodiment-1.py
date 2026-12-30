"""Zoom lens, 9 elements, 57.4 to 165.8 mm, f/4.61 to 5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d16, d20
    1: (1.129, 25.791, 20.587, 30.125378),
    2: (22.582, 12.985, 11.94, 47.72915),
    3: (45.635, 1.35, 0.522, 65.328566),
}


def rows(d5, d9, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (59.535, 1.85, 1.84666),  # 1
        (40.872, 0.25, None),
        (43.289, 5.5, 1.6968),
        (-1011.542, 1.0, None),
        (INF, d5, None),  # 5
        (-48.633, 1.0, 1.6968),
        (56.72, 5.2, None),
        (-341.045, 1.8, 1.8335),
        (-71.385, d9, None),
        (INF, 9.0, None),  # 10
        (-155.628, 1.0, 1.76182),
        (46.061, 0.37, None),
        (86.703, 2.75, 1.6968),
        (-41.957, 0.15, None),
        (29.741, 3.5, 1.48749),  # 15
        (-66.045, d16, None),
        (-343.007, 2.3, 1.75),
        (-40.93, 0.7, None),
        (-42.274, 1.0, 1.7725),
        (36.932, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870230A/embodiment-1")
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
