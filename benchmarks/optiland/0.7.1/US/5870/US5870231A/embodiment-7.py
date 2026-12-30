"""Zoom lens, 13 elements, 9.279 to 71.8725 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 39.8492, 8.1966, 6.075007),
    2: (23.3128, 18.0317, 5.1359, 9.1425),
    3: (39.8492, 1.5, 8.1493, 6.220658),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (75.5864, 2.0, 1.81264),  # 1
        (46.7543, 6.873, 1.57098),
        (4370.828, 0.1, None),
        (38.394, 4.924, 1.57098),
        (91.3196, d5, None),  # 5
        (102.2782, 1.2, 1.60548),
        (11.0306, 6.2361, None),
        (-25.0051, 1.2, 1.60548),
        (66.222, 0.15, None),
        (24.787, 2.4995, 1.84281),  # 10
        (69.3809, d11, None),
        (INF, 1.0, None),
        (108.1566, 2.5, 1.6052),
        (-39.08, 4.208, None),
        (16.9122, 2.4997, 1.6052),  # 15
        (-952.9516, 1.0964, None),
        (-38.4452, 1.0, 1.85649),
        (37.0738, d18, None),
        (50.7917, 6.5, 1.6052),
        (-23.3362, 0.1493, None),  # 20
        (21.3274, 6.5, 1.6052),
        (-317.4555, 1.17, None),
        (-22.2303, 1.5, 1.67158),
        (112.3342, 2.0, None),
        (INF, 5.0, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870231A/embodiment-7")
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
