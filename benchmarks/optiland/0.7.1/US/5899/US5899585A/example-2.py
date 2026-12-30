"""Zoom lens, 10 elements, 28.98 to 77.24 mm, f/3.46 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (33.01, 3.02, 37.895313),
    2: (11.68, 17.92, 37.881611),
    3: (1.32, 37.22, 37.832882),
}


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (121.258, 2.7, 1.58913),  # 1
        (562.347, 0.15, None),
        (57.493, 1.5, 1.70154),
        (17.462, 9.7, None),
        (-68.048, 1.3, 1.60311),  # 5
        (53.454, 0.52, None),
        (31.165, 3.61, 1.76182),
        (122.647, d8, None),
        (32.461, 2.98, 1.63854),
        (-92.028, 1.01, None),  # 10
        (INF, 0.2, None),
        (22.468, 2.28, 1.66672),
        (58.774, 1.0, None),
        (-122.788, 10.49, 1.78472),
        (17.495, 0.89, None),  # 15
        (33.488, 2.7, 1.58144),
        (-38.036, d17, None),
        (-65.881, 1.3, 1.65844),
        (83.201, 0.73, None),
        (407.244, 3.48, 1.54814),  # 20
        (-40.82, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5899585A/example-2")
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
