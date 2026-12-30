"""Copying lens with plastic elements at -40 °C, 6 elements, 99.91 mm, f/16. Optiland 0.7.1.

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
    (24.183, 4.831, 1.64),  # 1
    (30.987, 0.077, None),
    (25.367, 3.927, 1.59342),
    (17.333, 0.659, None),
    (-33.364, 2.806, 1.49969),  # 5
    (-23.476, 1.316, None),
    (23.476, 2.806, 1.49969),
    (33.364, 0.659, None),
    (-17.333, 3.927, 1.59342),
    (-25.367, 0.077, None),  # 10
    (-30.987, 4.831, 1.64),
    (-24.183, 89.18405, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753522A/example-2-cold")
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
