"""Endoscope objective, 6 elements, 1 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.099, 1.883),  # 1
    (0.3364, 0.1384, None),
    (0.7525, 0.2178, 1.72825),
    (-0.5937, 0.0792, 1.72916),
    (-6.6363, 0.2001, None),  # 5
    (INF, 0.0198, None),
    (8.9097, 0.1584, 1.51633),
    (-0.5278, 0.0198, None),
    (1.4245, 0.1979, 1.51633),
    (-0.7237, 0.0771, None),  # 10
    (-0.5271, 0.099, 1.84666),
    (-2.0374, 0.0792, None),
    (INF, 0.5937, 1.51633),
    (INF, 1.6822, 1.68893),
    (INF, 0.2969, 1.51633),  # 15
    (INF, -0.178358, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-8")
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
