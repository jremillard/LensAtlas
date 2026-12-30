"""Camera lens, 8 elements, 100 mm, f/1.8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (154.848, 4.13, 1.5697),  # 1
    (47.717, 29.95, None),
    (116.247, 35.07, 1.7725),
    (-58.237, 13.06, 1.589),
    (-461.944, 0.33, None),  # 5
    (97.093, 8.53, 1.757),
    (106.274, 18.05, None),
    (-90.705, 5.0, 1.6398),
    (145.37, 8.42, None),
    (-185.567, 7.95, 1.785),  # 10
    (-69.947, 0.33, None),
    (375.427, 3.0, 1.8052),
    (90.403, 13.5, 1.7495),
    (-147.336, 103.937507, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4174886A/embodiment-4")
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
