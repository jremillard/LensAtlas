"""Zoom lens, 8 elements, 17.8 to 7.2 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (10.38, 2.8, 0.235585),
    2: (5.53, 10.728, 0.235306),
    3: (1.0, 14.555, 0.235225),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.958, 1.3, 1.84666),  # 1
        (17.704, 1.2, None),
        (21.399, 5.1, 1.713),
        (-111.598, d4, None),
        (-760.919, 1.0, 1.713),  # 5
        (8.274, 1.7, None),
        (8.643, 2.4, 1.84666),
        (10.57, d8, None),
        (INF, 1.5, None),
        (9.74, 3.2, 1.7725),  # 10
        (-37.466, 2.1, None),
        (-10.765, 3.2, 1.84666),
        (12.107, 0.8, None),
        (233.851, 3.5, 1.7725),
        (-10.402, 0.1, None),  # 15
        (10.03, 3.6, 1.7725),
        (32.993, 2.0, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-4")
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
