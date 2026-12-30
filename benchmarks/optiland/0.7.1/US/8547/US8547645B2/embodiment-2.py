"""Camera lens, 9 elements, 59.2 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13, d17, d19
    1: (INF, 3.6709, 1.0453, 34.9979, 0.999893),
    2: (152.221, 9.5974, 12.0208, 53.1834, 0.999806),
    3: (94.2252, 3.67, 39.0369, 52.732, 0.999662),
}


def rows(d6, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (74.46, 4.8, 1.7725),  # 1
        (-342.785, 0.1, None),
        (27.711, 3.36, 1.883),
        (47.168, 4.428, None),
        (120.036, 1.05, 1.68893),  # 5
        (22.912, d6, None),
        (INF, 3.75, None),
        (-23.071, 1.5, 1.80518),
        (86.255, 4.5, 1.58144),
        (-63.297, 5.26, 1.883),  # 10
        (-34.74, 0.1, None),
        (139.071, 3.32, 1.83481),
        (-53.652, d13, None),
        (-100.523, 4.23, 1.92286),
        (-47.527, 4.8, None),  # 15
        (-38.705, 1.2, 1.92286),
        (-77.326, d17, None),
        (INF, 3.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8547645B2/embodiment-2")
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
out["m_2"] = magnification(lens)
print(json.dumps(out))
