"""Telephoto lens, 12 elements, 300 mm, f/4.5. Optiland 0.7.1.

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
    (86.285, 12.67, 1.43387),  # 1
    (-300.841, 0.3, None),
    (77.245, 9.41, 1.497),
    (1174.462, 1.6, None),
    (-515.938, 3.7, 1.72047),  # 5
    (154.16, 40.0, None),
    (218.479, 6.3, 1.80518),
    (-67.389, 3.5, 1.6779),
    (51.474, 6.17, None),
    (-119.627, 2.4, 1.7725),  # 10
    (106.859, 6.0, None),
    (161.676, 5.3, 1.51633),
    (-92.658, 0.1, None),
    (59.518, 8.0, 1.51454),
    (-48.475, 2.2, 1.80518),  # 15
    (-133.104, 8.23, None),
    (788.061, 3.8, 1.51633),
    (-76.596, 7.32, None),
    (-68.399, 2.1, 1.757),
    (68.857, 18.25, None),  # 20
    (77.137, 3.4, 1.80518),
    (204.62, 89.280335, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121978A/example-1")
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
