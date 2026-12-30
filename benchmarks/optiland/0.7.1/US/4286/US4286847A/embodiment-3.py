"""Camera lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (741.89, 7.29, 1.6975),  # 1
    (-9737.1, 0.4, None),
    (106.02, 5.67, 1.5168),
    (47.11, 17.31, None),
    (176.84, 5.05, 1.5168),  # 5
    (54.71, 32.45, None),
    (173.3, 20.82, 1.834),
    (7558.58, 18.07, None),
    (130.26, 10.88, 1.67),
    (-427.84, 15.47, None),  # 10
    (-665.16, 7.86, 1.8052),
    (109.14, 4.12, None),
    (-675.77, 8.12, 1.5168),
    (-70.39, 0.4, None),
    (-3960.4, 7.0, 1.6214),  # 15
    (-134.18, 152.212017, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4286847A/embodiment-3")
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
