"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5174, 1.883),  # 1
    (1.0649, 0.5156, None),
    (INF, 0.1203, None),
    (-7.2757, 1.0012, 1.92286),
    (-3.2252, 0.5821, None),  # 5
    (-5.6126, 0.2546, 1.92286),
    (-6.4197, 0.0647, None),
    (INF, 0.7736, None),
    (23.1334, 0.6333, 1.883),
    (-2.6059, 0.0569, None),  # 10
    (4.3225, 0.9048, 1.6516),
    (-1.6704, 0.3881, 1.92286),
    (-6.5845, 0.1294, None),
    (INF, 0.401, 1.51633),
    (INF, 0.7783, None),  # 15
    (INF, 0.7761, 1.51633),
    (INF, 0.0129, 1.513),
    (INF, 0.7761, 1.506),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9182585B2/lens-table-4")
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
