"""Camera lens, 7 elements, 28.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (17.1, 1.5, 1.54739),  # 1
    (9.282, 2.7, None),
    (12.91, 3.9, 1.84042),
    (-60.183, 1.1, 1.62588),
    (14.65, 5.0, None),  # 5
    (50.105, 3.3, 1.79668),
    (-10.659, 1.0, 1.6727),
    (43.956, 1.4, None),
    (-36.842, 3.0, 1.79668),
    (-13.025, 1.5, None),  # 10
    (-9.805, 1.5, 1.58144),
    (-14.846, 20.83, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528428A/embodiment-1")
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
