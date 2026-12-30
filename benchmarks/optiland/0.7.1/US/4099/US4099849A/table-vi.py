"""Camera lens, 9 elements, 35 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (31.195, 2.998, 1.517),  # 1
    (20.569, 7.074, None),
    (-96.642, 2.829, 1.785),
    (-58.277, 0.726, None),
    (18.356, 4.321, 1.723),  # 5
    (12.649, 11.925, None),
    (53.996, 2.8, 1.831),
    (-172.838, 3.0, None),
    (-22.95, 2.695, 1.741),
    (-276.177, 0.72, None),  # 10
    (-76.849, 6.081, 1.757),
    (-19.8, 2.0, None),
    (51.599, 3.0, 1.847),
    (31.353, 2.332, None),
    (82.914, 7.0, 1.8),  # 15
    (-25.647, 3.0, 1.805),
    (-57.034, 39.5947, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4099849A/table-vi")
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
