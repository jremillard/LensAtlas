"""Camera lens, 7 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (46.5365, 5.8088, 1.816),  # 1
    (53.2225, 0.3335, None),
    (31.316, 8.3383, 1.816),
    (50.8091, 4.3359, None),
    (182.327, 2.9044, 1.76182),  # 5
    (25.7941, 2.5559, None),
    (39.6304, 7.8127, 1.72),
    (-80.2598, 2.9174, 1.51633),
    (118.9013, 2.3235, None),
    (INF, 10.8922, None),  # 10
    (447.5011, 8.3328, 1.7725),
    (-212.8122, 3.9982, None),
    (-65.0478, 6.6671, 1.5927),
    (-87.3047, 43.707614, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4645312A/embodiment-1")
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
