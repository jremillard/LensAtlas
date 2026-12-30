"""Zoom lens, 24 elements, 9 to 359.67 mm, f/1.75 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 26
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d18, d25, d44
    1: (3.5, 0.88, 175.65, 3.3, 10.454458),
    2: (67.5, 33.07, 79.08, 3.69, 10.449354),
    3: (103.5, 24.18, 45.84, 9.81, 10.456363),
    4: (123.0, 1.73, 25.01, 33.59, 10.451982),
    5: (129.35, 0.12, 0.49, 53.38, 10.422774),
}


def rows(d8, d15, d18, d25, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (252.428, 5.5, 1.76168),  # 1
        (154.78, 1.76, None),
        (153.011, 26.0, 1.43496),
        (-1588.744, 0.3, None),
        (264.615, 11.67, 1.43496),  # 5
        (2203.678, 0.3, None),
        (132.304, 14.68, 1.49845),
        (422.091, d8, None),
        (439.445, 2.0, 1.82017),
        (35.093, 7.64, None),  # 10
        (-60.788, 1.8, 1.77621),
        (80.442, 5.52, None),
        (-51.762, 1.8, 1.77621),
        (59.597, 5.42, 1.93306),
        (-160.506, d15, None),  # 15
        (-394.814, 5.11, 1.48915),
        (-45.891, 1.8, 1.81265),
        (-54.91, d18, None),
        (214.35, 8.59, 1.49845),
        (-75.861, 0.3, None),  # 20
        (89.872, 2.5, 1.85501),
        (50.882, 10.54, 1.49845),
        (-192.468, 0.3, None),
        (62.121, 6.33, 1.48915),
        (361.084, d25, None),  # 25
        (INF, 2.43, None),
        (-103.32, 1.8, 1.79013),
        (33.001, 4.34, 1.81265),
        (137.665, 6.67, None),
        (-24.862, 1.6, 1.73234),  # 30
        (39.511, 10.02, 1.59911),
        (-25.976, 27.27, None),
        (-69.879, 4.7, 1.48915),
        (-29.569, 0.2, None),
        (-56.69, 2.2, 1.79013),  # 35
        (34.021, 7.63, 1.50349),
        (-57.671, 1.1, None),
        (121.776, 7.85, 1.55099),
        (-26.585, 2.2, 1.81265),
        (-87.415, 0.2, None),  # 40
        (68.561, 5.85, 1.51977),
        (-55.59, 5.0, None),
        (INF, 50.0, 1.51825),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084721A/embodiment-7")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
