"""Wide angle lens, 5 elements, 1.66 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 8  # not given in the patent
EPD = 0.083  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.419, 0.8, 1.73692),  # 1
    (4.935, 2.2, None),
    (54.415, 0.8, 1.73234),
    (3.965, 7.1, None),
    (10.02, 3.5, 1.50558),  # 5
    (-12.34, 4.5, None),
    (6.078, 2.5, 1.6738),
    (-5.538, 0.1, None),
    (-4.211, 1.0, 1.63004),
    (-7.975, 0.0, None),  # 10
    (INF, 4.5, 1.51825),
    (INF, 1.908, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933286A/embodiment-4")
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
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))
