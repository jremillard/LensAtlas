"""Copier lens with a beam splitter inside, 8 elements, 230 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (52.785, 12.929, 1.63854),  # 1
    (-180.012, 4.241, 1.58267),
    (39.4143, 3.534, None),
    (56.557, 7.486, 1.56883),
    (84.235, 3.473, None),  # 5
    (INF, 2.0, 1.5231),
    (INF, 2.0, 1.5231),
    (INF, 3.473, None),
    (-84.235, 7.486, 1.56883),
    (-56.557, 3.534, None),  # 10
    (-39.4143, 4.241, 1.58267),
    (180.012, 12.929, 1.63854),
    (-52.785, 199.655, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4159166A/example")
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
