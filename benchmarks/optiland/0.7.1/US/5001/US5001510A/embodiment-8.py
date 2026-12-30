"""Camera lens, 6 elements, 38.915 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 2.5, 1.51633),  # 1
    (INF, 2.0, None),
    (INF, 2.8, 1.51633),
    (INF, 5.2, None),
    (471.2135, 3.69, 1.72),  # 5
    (-139.1864, 0.15, None),
    (43.7508, 2.47, 1.62041),
    (15.347, 21.01, None),
    (32.2817, 10.8, 1.8044),
    (-45.5042, 0.51, None),  # 10
    (INF, 2.69, None),
    (-24.6471, 1.96, 1.78472),
    (37.5067, 2.05, None),
    (-24.1233, 2.94, 1.62041),
    (-17.8994, 0.6, None),  # 15
    (182.0581, 3.46, 1.61272),
    (-26.4501, 12.9, None),
    (INF, 2.0, 1.51633),
    (INF, 47.15015, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5001510A/embodiment-8")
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
