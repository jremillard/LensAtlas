"""Endoscope objective, 4 elements, 1.443 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.072  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.7692),  # 1
    (INF, 0.1, None),
    (INF, 0.57, 1.51633),
    (0.855, 0.13, None),
    (-5.076, 0.99, 1.497),  # 5
    (-0.728, 0.23, None),
    (2.601, 0.3, 1.84666),
    (1.19, 1.17, 1.72916),
    (INF, 0.38, None),
    (INF, 1.5, 1.51633),  # 10
    (INF, -0.121722, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6905462B1/example-6")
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
