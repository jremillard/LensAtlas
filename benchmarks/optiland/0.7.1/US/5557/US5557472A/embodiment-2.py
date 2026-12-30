"""Camera lens, 8 elements, 12.3 mm, f/0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.62  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.907, 5.4, 1.834),  # 1
    (-285.74, 0.35, None),
    (64.604, 1.9, 1.5),
    (40.142, 1.6, None),
    (-68.464, 1.5, 1.5),  # 5
    (8.523, 6.15, None),
    (-8.209, 2.0, 1.84666),
    (-11.874, 3.02, None),
    (-141.119, 6.81, 1.84666),
    (17.702, 7.87, 1.7725),  # 10
    (-23.085, 0.1, None),
    (26.152, 6.09, 1.5),
    (-39.173, 0.1, None),
    (15.759, 5.69, 1.804),
    (32.932, 6.26, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, -0.000147, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5557472A/embodiment-2")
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
