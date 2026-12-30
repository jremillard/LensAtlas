"""Zoom lens, 17 elements, 36 to 195.6 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d29, d33
    1: (1.854, 26.096, 13.526, 1.634, 41.579206),
    2: (31.234, 14.219, 7.92, 19.102, 41.584929),
    3: (49.461, 2.728, 5.817, 32.508, 41.611399),
}


def rows(d5, d13, d23, d29, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (265.393, 2.29, 1.80518),  # 1
        (78.3444, 7.98, 1.497),
        (-179.2276, 0.2, None),
        (59.2582, 4.86, 1.744),
        (173.2891, d5, None),  # 5
        (127.9258, 1.42, 1.7865),
        (19.068, 5.0216, None),
        (-48.5847, 1.39, 1.7865),
        (88.3633, 0.1905, None),
        (37.0317, 4.7, 1.84666),  # 10
        (-64.4623, 1.55, None),
        (-33.2011, 1.39, 1.7865),
        (804.1678, d13, None),
        (INF, 0.9524, None),
        (86.0419, 3.4714, 1.617),  # 15
        (-52.5565, 0.19, None),
        (74.5381, 6.0851, 1.51821),
        (-34.8404, 1.2981, 1.74),
        (-514.3567, 1.4146, None),
        (30.3372, 5.0864, 1.52542),  # 20
        (192.4854, 8.7098, None),
        (-99.7097, 2.1182, 1.8061),
        (50.1429, d23, None),
        (2745.5254, 3.75, 1.51742),
        (-41.1151, 0.2, None),  # 25
        (70.8046, 7.1146, 1.51742),
        (-28.5245, 1.2381, None),
        (-25.1132, 1.46, 1.834),
        (-76.0758, d29, None),
        (1072.0189, 3.55, 1.5927),  # 30
        (-75.3048, 0.135, None),
        (-60.0519, 2.14, 1.7725),
        (-249.2861, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4789229A/embodiment-1")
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
