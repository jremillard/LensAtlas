"""Projection lens, 5 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.3593, 0.0975, 1.6301),  # 1
    (2.5567, 0.0232, None),
    (0.8185, 0.0668, 1.6304),
    (1.2028, 0.1566, None),
    (-0.3651, 0.0228, 1.8),  # 5
    (0.4288, 0.0884, None),
    (-0.884, 0.1089, 1.6588),
    (-0.3967, 0.0958, None),
    (0.5886, 0.1262, 1.7018),
    (-4.4722, 0.0532, None),  # 10
    (INF, 0.3503, 1.5163),
    (INF, 0.145468, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6295166B1/table-i")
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
