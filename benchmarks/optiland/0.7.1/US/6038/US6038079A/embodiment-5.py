"""Sapphire endoscope objective, 0.85 mm, f/2.5, flat image. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.043  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.61, 1.768),  # 1
    (INF, 0.0, None),
    (INF, 0.1, None),
    (INF, 0.1, None),
    (1.552, 0.3997, 1.768),  # 5
    (1.378, 0.06676, None),
    (-1.562, 0.5659, 1.768),
    (-0.8066, 0.0, None),
    (0.9992, 0.8409, 1.768),
    (1.859, 0.3496, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038079A/embodiment-5")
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
