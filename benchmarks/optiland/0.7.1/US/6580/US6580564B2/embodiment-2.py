"""Wide-angle zoom projection lens, 1.43 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d17, d21, d25
    1: (INF, 0.093, 0.805, 1.024, 0.146, 0.158),
    2: (INF, 0.093, 0.57, 0.804, 0.279, 0.48),
    3: (INF, 0.093, 0.347, 0.468, 0.444, 0.874),
    4: (44.72, 0.035, 0.849, 1.024, 0.146, 0.158),
    5: (44.72, 0.035, 0.615, 0.804, 0.279, 0.48),
    6: (44.72, 0.035, 0.392, 0.468, 0.444, 0.874),
}


def rows(d8, d10, d17, d21, d25):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (3.964, 0.319, 1.713),  # 1
        (16.234, 0.008, None),
        (2.863, 0.129, 1.7725),
        (1.267, 0.328, None),
        (4.025, 0.107, 1.713),  # 5
        (1.595, 0.496, None),
        (-1.606, 0.1, 1.48749),
        (-1.772, d8, None),
        (-2.488, 0.099, 1.497),
        (4.449, d10, None),  # 10
        (-8.421, 0.084, 1.84666),
        (2.674, 0.317, 1.8042),
        (-3.278, 0.006, None),
        (4.031, 0.171, 1.80518),
        (-19.471, 0.006, None),  # 15
        (4.128, 0.251, 1.80518),
        (29.01, d17, None),
        (1.433, 0.069, 1.80518),
        (1.096, 0.088, None),
        (1.151, 0.236, 1.51823),  # 20
        (-10.896, d21, None),
        (5.735, 0.048, 1.80518),
        (1.171, 0.113, None),
        (9.898, 0.109, 1.8061),
        (-4.729, d25, None),  # 25
        (-1.168, 0.088, 1.80518),
        (3.195, 0.316, 1.48749),
        (-1.639, 0.006, None),
        (7.261, 0.305, 1.713),
        (-2.091, 0.006, None),  # 30
        (3.391, 0.22, 1.84666),
        (-16.494, 0.397, None),
        (INF, 1.348, 1.51633),
        (INF, 0.03267905, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580564B2/embodiment-2")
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
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
