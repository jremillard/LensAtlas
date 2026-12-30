"""Camera lens, 7 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (52.1997, 5.8063, 1.816),  # 1
    (59.0464, 0.3334, None),
    (29.9107, 7.3346, 1.816),
    (45.754, 5.3342, None),
    (131.7944, 2.9031, 1.76182),  # 5
    (23.8092, 2.5548, None),
    (33.5841, 7.8093, 1.72),
    (-84.0763, 2.9162, 1.51633),
    (79.807, 2.3225, None),
    (INF, 14.1832, None),  # 10
    (609.6062, 8.3347, 1.7725),
    (-139.941, 5.5168, None),
    (-133.1382, 6.6678, 1.5927),
    (-354.2207, 40.570526, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4645312A/embodiment-2")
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
