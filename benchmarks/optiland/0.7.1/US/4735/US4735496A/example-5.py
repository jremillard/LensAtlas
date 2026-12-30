"""Copying lens, 5 elements, 82.939 to 88.534 mm, f/8. Optiland 0.7.1.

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

POSITIONS = {  # d2, d8, d10
    1: (2.0, 2.222, 164.8458),
    2: (4.909, 5.453, 117.5036),
}


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-46.804, 1.8, 1.64769),  # 1
        (-99.643, d2, None),
        (17.387, 5.742, 1.726),
        (14.815, 4.163, None),
        (39.466, 2.655, 1.618),  # 5
        (-39.466, 4.163, None),
        (-14.815, 5.742, 1.726),
        (-17.387, d8, None),
        (99.643, 1.8, 1.64769),
        (46.804, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735496A/example-5")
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
radius, thickness, index = table[4]
out["f3"] = focal_length(build([(radius, thickness, index), (table[5][0], 0.0, None)]))
out["f1"] = None  # this program cannot calculate it
print(json.dumps(out))
