"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2486, 1.883),  # 1
    (0.584, 0.6133, None),
    (3.4956, 0.6906, 1.7859),
    (-1.1967, 0.0663, None),
    (INF, 0.221, 1.52287),  # 5
    (INF, 0.0166, None),
    (INF, 0.6077, 1.52),
    (INF, 0.4807, None),
    (6.0669, 0.7238, 1.60311),
    (-0.847, 0.1989, 1.84666),  # 10
    (-2.2459, 0.8729, None),
    (2.7182, 0.453, 1.72916),
    (INF, 0.8287, 1.54814),
    (INF, 0.221, 1.52287),
    (INF, -0.095905, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5208702A/embodiment-7")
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
