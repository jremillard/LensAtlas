"""Zoom lens, 18 elements, 96.7 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (101.819, 2.65, 1.80518),  # 1
    (47.457, 9.95, 1.51633),
    (-165.529, 0.15, None),
    (45.047, 6.1, 1.60311),
    (282.535, 32.4492, None),  # 5
    (208.567, 1.2, 1.7725),
    (18.282, 4.37, None),
    (-22.696, 1.1, 1.6968),
    (22.696, 3.2, 1.84666),
    (-421.934, 2.9282, None),  # 10
    (-26.413, 1.1, 1.6968),
    (-219.338, 2.7, None),
    (INF, 1.3, None),
    (97.936, 5.2, 1.6968),
    (-25.605, 0.1, None),  # 15
    (33.769, 4.0, 1.6968),
    (-154.198, 2.13, None),
    (-28.657, 1.4, 1.80518),
    (214.951, 0.1, None),
    (22.532, 5.17, 1.63854),  # 20
    (-125.382, 12.68, None),
    (95.214, 1.2, 1.7725),
    (16.772, 1.21, None),
    (26.094, 3.15, 1.72342),
    (INF, 3.32, None),  # 25
    (-10.31489, 3.0, 1.509),
    (INF, 2.0, 1.80518),
    (16.826, 1.57, None),
    (48.233, 3.4, 1.7725),
    (-46.395, 0.1, None),  # 30
    (14.787, 5.0, 1.7725),
    (-165.466, 2.0, None),
    (INF, 6.0, 1.51633),
    (INF, 2.11888, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4871240A/embodiment-2-97-mm")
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
