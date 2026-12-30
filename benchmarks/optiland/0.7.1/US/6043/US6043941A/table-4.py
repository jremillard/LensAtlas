"""Camera lens, 4 elements, 5.81 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 0.29  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.71, 1.9, 1.51825),  # 1
    (3.466, 4.0, None),
    (INF, 3.0, 1.92764),
    (-15.678, 0.8, None),
    (INF, 2.0, None),  # 5
    (22.077, 3.0, 1.73234),
    (-4.134, 0.3, None),
    (-3.606, 0.6, 1.92764),
    (-5.756, 0.0, None),
    (INF, 4.2, 1.51825),  # 10
    (INF, 5.644411, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6043941A/table-4")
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
out["bf_lens"] = None  # this program cannot calculate it
print(json.dumps(out))
