"""Zoom lens, 9 elements, 4.8 to 13 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.491, 9.341, 4.506, 1.0, 5.536925),
    2: (6.776, 4.056, 2.696, 2.81, 5.536576),
    3: (9.429, 1.403, 1.544, 3.961, 5.536908),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (38.156, 0.991, 1.81263),  # 1
        (19.061, 1.843, None),
        (45.212, 3.293, 1.62555),
        (-72.972, 0.2, None),
        (16.27, 2.879, 1.77621),  # 5
        (48.45, d6, None),
        (33.344, 0.711, 1.8393),
        (4.743, 2.339, None),
        (-12.099, 0.722, 1.71615),
        (9.023, 2.49, 1.85505),  # 10
        (-37.107, d11, None),
        (INF, 1.68, None),
        (22.381, 2.118, 1.71615),
        (-20.903, d14, None),
        (11.707, 1.099, 1.85505),  # 15
        (4.936, 3.646, 1.62555),
        (-15.735, d17, None),
        (INF, 4.21, 1.51872),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6222681B1/embodiment-2")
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
