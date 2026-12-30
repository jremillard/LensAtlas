"""Zoom lens, 18 elements, 35.13 to 104.93 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d28, d30
    1: (2.0, 31.0, 9.72, 0.2, 34.98519),
    2: (16.5, 16.5, 5.0, 19.42, 34.98206),
    3: (30.0, 3.0, 5.86, 32.06, 34.97842),
}


def rows(d5, d12, d22, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (1685.046, 2.0, 1.80518),  # 1
        (137.358, 5.0, 1.6223),
        (-546.643, 0.2, None),
        (56.914, 5.0, 1.6968),
        (391.533, d5, None),  # 5
        (335.982, 1.2, 1.816),
        (19.658, 6.55, None),
        (-65.425, 2.3, 1.80518),
        (-42.732, 1.2, 1.816),
        (-355.394, 0.2, None),  # 10
        (35.932, 2.5, 1.80518),
        (91.601, d12, None),
        (41.828, 4.5, 1.62299),
        (-21.388, 1.0, 1.80518),
        (-48.271, 0.2, None),  # 15
        (29.922, 3.0, 1.6968),
        (-109.384, 2.43, None),
        (1809.543, 2.5, 1.80518),
        (-29.369, 1.2, 1.816),
        (66.894, 2.6, None),  # 20
        (-32.694, 1.0, 1.7859),
        (39.471, d22, None),
        (-60.366, 3.0, 1.713),
        (-25.579, 1.0, 1.80518),
        (-28.919, 0.2, None),  # 25
        (754.056, 1.0, 1.834),
        (23.608, 6.5, 1.51633),
        (-53.665, d28, None),
        (41.426, 7.0, 1.51633),
        (221.545, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4501475A/embodiment-3")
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
