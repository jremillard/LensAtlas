"""Endoscope objective, 5 elements, 0.95018 mm, f/4.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.95),  # 1
    (0.7412, 0.41, None),
    (INF, 0.4, 1.52287),
    (INF, 0.0589, None),
    (3.163, 1.356, 1.8061),  # 5
    (-1.662, 0.2545, None),
    (INF, 0.03, None),
    (INF, 1.0, 1.494),
    (INF, 0.0687, None),
    (2.2215, 1.16, 1.72916),  # 10
    (-1.232, 0.2187, 1.92286),
    (INF, 0.4787, None),
    (2.9114, 0.8, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.4, 1.6109),  # 15
    (INF, 0.01, 1.52),
    (INF, 0.02, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6558316B2/embodiment-4")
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
