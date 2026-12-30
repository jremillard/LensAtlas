"""Endoscope objective, 5 elements, 1.0038 mm, f/3.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.29, 1.88299),  # 1
    (4.7887, 0.29, 1.48749),
    (0.7497, 0.19, None),
    (INF, 0.0, None),
    (-25.2689, 1.14, 1.741),  # 5
    (-0.9201, 0.14, None),
    (9.1017, 0.72, 1.83481),
    (-0.9252, 0.29, 2.00272),
    (-2.3753, 0.23, None),
    (INF, 2.08, 1.88299),  # 10
    (INF, 0.01, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9442283B2/example-6")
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
