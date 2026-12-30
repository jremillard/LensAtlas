"""Wide-angle projection lens, 21.9 mm, F/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (85.92, 5.37, 1.699),  # 1
    (-424.787, 0.3, None),
    (74.31, 1.7, 1.489),
    (17.132, 9.55, None),
    (-33.976, 1.25, 1.574),  # 5
    (33.018, 4.86, None),
    (152.349, 6.08, 1.839),
    (-48.861, 4.33, None),
    (80.815, 3.22, 1.839),
    (-127.457, 13.24, None),  # 10
    (30.306, 4.65, 1.699),
    (-52.536, 0.15, None),
    (54.818, 0.85, 1.768),
    (18.17, 7.64, None),
    (-14.986, 1.1, 1.854),  # 15
    (39.555, 7.65, 1.591),
    (-22.056, 0.26, None),
    (199.557, 5.19, 1.696),
    (-38.866, 0.1, None),
    (59.738, 4.99, 1.854),  # 20
    (-117.392, 3.14, None),
    (INF, 26.32, 1.518),
    (INF, 4.76, None),
    (INF, 0.04932864, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6671102B2/example-4")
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
