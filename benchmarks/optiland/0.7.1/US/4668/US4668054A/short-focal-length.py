"""Camera lens, 6 elements, 39.33 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.784, 3.6, 1.7725),  # 1
    (31.9, 1.97, None),
    (-57.494, 1.0, 1.7847),
    (24.607, 2.8, None),
    (28.691, 3.72, 1.8061),  # 5
    (-49.393, 0.46, None),
    (INF, 3.48, None),
    (-166.151, 4.23, 1.883),
    (-19.461, 0.78, None),
    (-12.39, 0.86, 1.5927),  # 10
    (739.388, 3.37, None),
    (-20.157, 1.5, 1.50137),
    (-20.952, 18.57924, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4668054A/short-focal-length")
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
