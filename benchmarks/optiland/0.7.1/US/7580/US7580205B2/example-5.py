"""Camera lens, 6 elements, 1.8 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.089  # no value depends on it

ROWS = [  # radius, thickness, index
    (18.99, 1.55, 1.8348),  # 1
    (3.51, 2.16, None),
    (INF, 0.8, 1.7725),
    (2.8, 0.89, None),
    (17.17, 2.66, 1.8467),  # 5
    (-6.66, 1.55, None),
    (INF, 0.34, None),
    (28.69, 3.0, 1.755),
    (-5.15, 0.23, None),
    (6.54, 2.88, 1.5831),  # 10
    (-2.9, 1.09, 1.9229),
    (-11.34, 2.25, None),
    (INF, 0.4, 1.5168),
    (INF, 0.25, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7580205B2/example-5")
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
