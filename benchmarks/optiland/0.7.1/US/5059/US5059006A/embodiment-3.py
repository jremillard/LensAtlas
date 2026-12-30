"""Zoom lens, 11 elements, 36 to 102 mm, f/3.23 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d21
    1: (12.644, 11.438, 4.679715),
    2: (8.572, 4.127, 26.778),
    3: (1.631, 1.704, 54.41148),
}


def rows(d4, d14, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-63.099, 1.4, 1.755),  # 1
        (21.488, 1.14, None),
        (22.869, 4.59, 1.64769),
        (3112.066, d4, None),
        (21.745, 3.52, 1.713),  # 5
        (-36.401, 0.7, 1.84666),
        (-69.826, 0.9, None),
        (INF, 0.8, None),
        (17.744, 2.08, 1.56384),
        (71.805, 0.81, None),  # 10
        (-41.227, 3.7, 1.834),
        (15.442, 2.4, None),
        (30.802, 2.56, 1.56384),
        (-21.612, d14, None),
        (-46.434, 3.029, 1.5168),  # 15
        (-17.977, 2.538, None),
        (-17.62, 2.233, 1.755),
        (41.394, 5.598, 1.69895),
        (-41.474, 2.833, None),
        (-20.621, 1.748, 1.6968),  # 20
        (-71.549, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5059006A/embodiment-3")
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
