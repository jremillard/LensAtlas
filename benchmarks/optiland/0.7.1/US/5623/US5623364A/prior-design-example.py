"""Zoom lens, 15 elements, 36.1 to 192.3 mm, f/4.3 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (1.0, 26.0997, 9.6557, 10.868, 40.002473),
    2: (22.3558, 14.3102, 4.0029, 25.4772, 40.001471),
    3: (37.128, 1.0, 1.0489, 38.2818, 39.993298),
}


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (118.4762, 1.2, 1.80518),  # 1
        (63.5264, 7.5, 1.497),
        (-298.9257, 0.2, None),
        (45.3712, 5.645, 1.617),
        (118.7164, d5, None),  # 5
        (88.5311, 1.2, 1.804),
        (17.8729, 5.711, None),
        (-36.8519, 1.2, 1.7725),
        (482.4223, 0.2, None),
        (34.0995, 4.563, 1.80518),  # 10
        (-46.6526, 1.572, None),
        (-32.2022, 1.2, 1.7725),
        (89.4593, d13, None),
        (INF, 1.0, None),
        (89.3633, 3.045, 1.713),  # 15
        (-70.7554, 0.2, None),
        (28.7598, 4.163, 1.50378),
        (-110.4685, 1.418, None),
        (-49.2476, 1.82, 1.80518),
        (104.0668, d20, None),  # 20
        (104.3552, 4.063, 1.74),
        (-71.7427, 2.646, None),
        (33.1108, 1.2, 1.80518),
        (19.725, 2.686, None),
        (82.4287, 2.984, 1.48749),  # 25
        (-144.2658, 2.019, None),
        (19.4733, 2.419, 1.53996),
        (20.9557, d28, None),
        (-131.5403, 6.0, 1.883),
        (-150.3102, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5623364A/prior-design-example")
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
