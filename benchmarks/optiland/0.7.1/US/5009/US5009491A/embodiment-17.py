"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.03 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (34.684, 1.3, 0.5108935),
    2: (16.865, 7.748, 0.5105966),
    3: (1.5, 23.714, 0.5101188),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (561.158, 1.2, 1.691),  # 1
        (43.345, 1.9, None),
        (-95.645, 1.2, 1.691),
        (23.288, 3.4, 1.7552),
        (85.335, d5, None),  # 5
        (119.382, 1.1, 1.80513),
        (23.709, 5.0, 1.713),
        (-49.546, 0.1, None),
        (32.517, 3.2, 1.713),
        (-361.689, d10, None),  # 10
        (INF, 1.5, None),
        (10.894, 5.0, 1.7725),
        (11.433, 2.6, None),
        (-75.229, 1.5, 1.7569),
        (9.773, 2.6, None),  # 15
        (-174.78, 1.95, 1.713),
        (-17.886, 0.1, None),
        (17.635, 2.7, 1.713),
        (-35.408, 1.5, None),
        (INF, 8.5, 1.45851),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-17")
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
