"""Wide-angle projection lens, 21.3 mm, F/1.54. Optiland 0.7.1.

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
    (45.273, 2.2, 1.812),  # 1
    (26.541, 2.93, None),
    (36.33, 6.91, 1.839),
    (16212.03, 0.58, None),
    (41.354, 1.55, 1.605),  # 5
    (14.567, 7.79, None),
    (-31.099, 1.2, 1.489),
    (29.545, 3.45, None),
    (63.761, 7.86, 1.839),
    (-46.435, 12.25, None),  # 10
    (29.008, 6.69, 1.699),
    (-41.829, 0.1, None),
    (60.779, 1.2, 1.573),
    (19.043, 6.91, None),
    (-15.709, 1.05, 1.812),  # 15
    (33.183, 7.62, 1.518),
    (-20.758, 0.2, None),
    (-279.17, 3.52, 1.661),
    (-35.717, 0.1, None),
    (42.723, 6.14, 1.705),  # 20
    (-77.679, 3.69, None),
    (INF, 25.61, 1.518),
    (INF, 0.09, None),
    (INF, 0.23, 1.763),
    (INF, 0.09, None),  # 25
    (INF, 0.5, 1.542),
    (INF, 0.09, None),
    (INF, 0.37, 1.462),
    (INF, 5.115602, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6671102B2/example-1")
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
