"""Camera lens, 7 elements, 35.6 mm, f/2.8. Optiland 0.7.1.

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
    (20.6, 3.28, 1.7725),  # 1
    (127.73, 0.97, None),
    (-60.21, 1.35, 1.62588),
    (20.49, 1.79, None),
    (-39.22, 1.39, 1.57099),  # 5
    (57.97, 2.71, 1.7725),
    (-26.93, 1.77, None),
    (INF, 2.19, None),
    (19.78, 2.6, 1.834),
    (-103.02, 0.83, None),  # 10
    (-26.64, 1.47, 1.71736),
    (21.09, 1.67, None),
    (-30.68, 3.01, 1.6935),
    (-14.88, 25.692203, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830474A/example-3")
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
