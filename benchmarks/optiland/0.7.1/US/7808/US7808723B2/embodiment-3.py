"""Camera lens, 9 elements, 56.36 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d15
    1: (INF, 1.0),
    2: (343.84, 13.18),
}


def rows(d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (54.3, 4.85, 1.7725),  # 1
        (373.73, 0.1, None),
        (29.989, 5.98, 1.8061),
        (53.34, 2.55, None),
        (66.762, 1.41, 1.69895),  # 5
        (19.465, 9.58, None),
        (-150.0, 2.0, 1.58144),
        (INF, 5.51, None),
        (-19.38, 1.5, 1.76182),
        (75.21, 9.42, 1.834),  # 10
        (-29.25, 0.1, None),
        (-244.668, 3.38, 1.8061),
        (-60.0, 0.1, None),
        (110.0, 3.78, 1.5924),
        (-177.69, d15, None),  # 15
        (INF, 3.0, 1.48749),
        (-181.168, 37.62, None),
        (INF, 2.0, 1.51633),
        (INF, 0.02, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808723B2/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
