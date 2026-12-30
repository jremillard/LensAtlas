"""Camera lens, 9 elements, 100 mm, f/0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (186.739, 12.374, 1.788309),  # 1
    (730.801, 0.99, None),
    (112.084, 21.778, 1.788309),
    (INF, 6.827, 1.698951),
    (103.252, 24.252, None),  # 5
    (-117.029, 6.48, 1.7484),
    (242.508, 18.808, 1.788309),
    (-177.686, 21.782, None),
    (72.84, 17.224, 1.69734),
    (377.704, 22.563, None),  # 10
    (79.802, 20.491, 1.69734),
    (-79.802, 5.4, 1.698951),
    (202.9, 11.047, None),
    (-66.238, 4.356, 1.805182),
    (INF, 2.792, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4178075A/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
