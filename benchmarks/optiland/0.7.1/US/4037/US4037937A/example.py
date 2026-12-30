"""Copying lens, 12 elements, 100 to 161.898 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d13, d19, d25
    1: (17.93378, 1.088785, 1.088785, 17.93378, 486.9035),
    2: (10.67783, 8.344735, 8.344735, 10.67783, 440.408),
    3: (3.42188, 15.600685, 15.600685, 3.42188, 289.644),
    4: (10.67783, 8.344735, 8.344735, 10.67783, 138.8804),
    5: (17.93378, 1.088785, 1.088785, 17.93378, 92.3842),
}


def rows(d6, d12, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (45.35861, 2.10601, 1.6236),  # 1
        (68.40033, 5.75499, None),
        (-55.76736, 0.99857, 1.55957),
        (35.21118, 1.30032, None),
        (38.29087, 3.64275, 1.53269),  # 5
        (316.18198, d6, None),
        (INF, 2.59752, 1.69346),
        (-52.4948, 0.02489, None),
        (-556.98922, 0.76526, 1.66691),
        (55.4034, 0.90213, None),  # 10
        (62.87554, 1.80738, 1.66986),
        (INF, d12, None),
        (INF, d13, None),
        (INF, 1.80738, 1.66986),
        (-62.87554, 0.90213, None),  # 15
        (-55.4034, 0.76526, 1.66691),
        (556.98922, 0.02489, None),
        (52.4948, 2.59752, 1.69346),
        (INF, d19, None),
        (-316.18198, 3.64275, 1.53269),  # 20
        (-38.29087, 1.30032, None),
        (-35.21118, 0.99857, 1.55957),
        (55.76736, 5.75499, None),
        (-68.40033, 2.10601, 1.6236),
        (-45.35861, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4037937A/example")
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
