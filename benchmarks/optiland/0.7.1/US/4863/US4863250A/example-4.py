"""Laser scanning lens, 7 elements, 749.35 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-111.215, 21.59, 1.63854),  # 1
    (-690.464, 8.25, None),
    (-290.18, 38.0, 1.48749),
    (-180.385, 1.0, None),
    (1321.4, 34.22, 1.6968),  # 5
    (-217.968, 37.82, None),
    (1103.738, 26.95, 1.48749),
    (-608.753, 55.8, None),
    (-218.895, 13.0, 1.74),
    (-617.952, 636.49, None),  # 10
    (1182.039, 65.96, 1.51633),
    (INF, 56.18, None),
    (1182.039, 65.96, 1.51633),
    (INF, 130.3689, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863250A/example-4")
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
