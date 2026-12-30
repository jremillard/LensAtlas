"""Projection lens, 9 elements, 76.02 mm. Optiland 0.7.1.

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
    (103.747, 3.0, 1.60621),  # 1
    (47.374, 7.0, None),
    (64.533, 10.0, 1.51884),
    (773.355, 10.0, None),
    (INF, 18.0, 1.51884),  # 5
    (INF, 18.0, 1.51884),
    (INF, 5.0, None),
    (68.275, 8.25, 1.77735),
    (-241.619, 0.2, None),
    (84.802, 7.63, 1.77735),  # 10
    (-776.696, 4.98, None),
    (-147.871, 2.0, 1.81499),
    (44.373, 13.92, None),
    (-32.869, 2.0, 1.65364),
    (629.2, 4.98, None),  # 15
    (-70.218, 8.63, 1.77735),
    (-37.923, 0.2, None),
    (-2273.108, 4.73, 1.77735),
    (-154.565, 0.2, None),
    (83.886, 10.22, 1.77735),  # 20
    (-304.247, 4.98, None),
    (INF, 56.0, 1.51884),
    (INF, 2.006379, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552938A/embodiment-5")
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
