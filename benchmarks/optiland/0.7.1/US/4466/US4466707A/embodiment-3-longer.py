"""Camera lens with exchangeable component, 7 elements, 58.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.985, 1.3, 1.7552),  # 1
    (11.422, 5.14, 1.6968),
    (47.278, 12.11, None),
    (-20.41, 0.8, 1.6968),
    (13.028, 2.0, 1.54869),  # 5
    (82.472, 1.5, None),
    (41.641, 1.3, 1.5927),
    (22.44, 3.88, 1.7725),
    (-34.586, 4.28, None),
    (-11.246, 1.7, 1.51742),  # 10
    (-15.42, 22.29251, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4466707A/embodiment-3-longer")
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
