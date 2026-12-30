"""Camera lens, 6 elements, 296.5 mm, f/5.6. Optiland 0.7.1.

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
    (101.5, 8.5, 1.56384),  # 1
    (-121.75, 3.15, None),
    (-111.8, 4.6, 1.6727),
    (-1945.2, 52.93, None),
    (28.17, 4.47, 1.58913),  # 5
    (25.6, 6.35, None),
    (INF, 1.3, None),
    (291.68, 2.6, 1.76182),
    (848.95, 1.6, 1.4059),
    (96.36, 70.0, None),  # 10
    (INF, 1.5, 1.51633),
    (INF, 97.32255, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5073017A/numerical-embodiment")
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
