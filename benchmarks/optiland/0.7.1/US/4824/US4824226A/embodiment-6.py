"""Zoom lens, 17 elements, 8.7 to 49.7 mm, f/1.22 to 1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d12, d33
    1: (1.0, 24.716, 1.846, 3.816391),
    2: (13.459, 10.477, 3.626, 3.816897),
    3: (21.661, 4.2, 1.7, 3.817769),
}


def rows(d5, d10, d12, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (111.11111, 1.6, 1.80518),  # 1
        (36.94311, 7.0, 1.5168),
        (-68.57558, 0.1, None),
        (27.50053, 4.0, 1.713),
        (77.06421, d5, None),  # 5
        (277.75463, 0.8, 1.78831),
        (12.45305, 3.2, None),
        (-16.0993, 0.9, 1.713),
        (14.08035, 3.55, 1.80518),
        (-112.02519, d10, None),  # 10
        (-21.44838, 0.8, 1.805),
        (-231.70922, d12, None),
        (422.72931, 4.4, 1.713),
        (-23.86806, 0.1, None),
        (58.06567, 3.4, 1.713),  # 15
        (-65.20154, 0.1, None),
        (INF, 5.0, 1.5168),
        (INF, 1.5, None),
        (INF, 2.5, None),
        (29.24549, 3.4, 1.691),  # 20
        (123.85527, 3.0, None),
        (-21.05501, 1.1, 1.80518),
        (-116.48536, 9.0, None),
        (64.19676, 3.8, 1.691),
        (-31.37041, 0.1, None),  # 25
        (26.73822, 1.0, 1.80518),
        (13.1744, 3.6, None),
        (19.12575, 4.5, 1.713),
        (-111.01341, 6.56, None),
        (INF, 2.5, 1.5168),  # 30
        (INF, 3.83, None),
        (INF, 1.5, 1.5168),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4824226A/embodiment-6")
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
