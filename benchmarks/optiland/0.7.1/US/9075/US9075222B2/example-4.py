"""Camera lens, 6 elements, 28.803 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.8064, 0.81, 1.688931),  # 1
    (7.1745, 4.0, 1.882997),
    (28.8045, 2.5, None),
    (INF, 4.0, None),
    (-9.7455, 0.81, 1.84666),  # 5
    (28.7151, 4.2, 1.903658),
    (-12.0227, 2.7, None),
    (-7.6415, 1.0, 1.622992),
    (-12.6468, 1.06, None),
    (40.1368, 4.6, 1.712995),  # 10
    (-61.2506, 2.5, None),
    (INF, 2.8, 1.55),
    (INF, 6.537532, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9075222B2/example-4")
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
