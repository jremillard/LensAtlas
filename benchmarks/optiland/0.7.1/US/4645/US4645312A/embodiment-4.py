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
    (53.093, 5.8053, 1.816),  # 1
    (59.9196, 0.3333, None),
    (29.5248, 8.3333, 1.816),
    (49.9079, 4.3333, None),
    (139.2884, 2.9026, 1.76182),  # 5
    (23.8537, 2.5543, None),
    (37.4819, 7.808, 1.72),
    (-80.2117, 2.9157, 1.51633),
    (97.2536, 2.3221, None),
    (INF, 13.9245, None),  # 10
    (327.45, 8.7942, 1.7725),
    (-293.7912, 5.8477, None),
    (-66.4262, 7.3688, 1.5927),
    (-87.7115, 36.94379, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4645312A/embodiment-4")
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
