"""Copying lens, 6 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.596, 5.636, 1.7859),  # 1
    (117.574, 0.431, None),
    (157.028, 3.372, 1.64769),
    (23.391, 2.287, None),
    (36.434, 2.545, 1.6935),  # 5
    (59.491, 5.086, None),
    (-59.491, 2.545, 1.6935),
    (-36.434, 2.287, None),
    (-23.391, 3.372, 1.64769),
    (-157.028, 0.431, None),  # 10
    (-117.574, 5.636, 1.7859),
    (-30.596, 184.643, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4859044A/example-1")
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
