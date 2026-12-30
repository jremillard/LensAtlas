"""Zoom lens, 10 elements, 10.2 to 29.4 mm, f/1.43 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.51  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (37.826, 1.0, 0.3070624),
    2: (20.37, 6.671, 0.3069983),
    3: (2.2, 23.686, 0.3064577),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-76.342, 1.3, 1.6935),  # 1
        (19.137, 2.9, 1.80518),
        (35.913, d3, None),
        (-82.466, 1.0, 1.80518),
        (36.972, 3.1, 1.691),  # 5
        (-31.7, 0.1, None),
        (28.563, 2.5, 1.691),
        (-147.799, d8, None),
        (INF, 5.0, 1.5168),
        (INF, 1.2, None),  # 10
        (INF, 1.4, None),
        (7.573, 3.0, 1.805),
        (12.151, 0.9, None),
        (48.218, 1.8, 1.7569),
        (5.659, 2.2, None),  # 15
        (19.107, 2.6, 1.6935),
        (-18.0212, 2.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-10")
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
