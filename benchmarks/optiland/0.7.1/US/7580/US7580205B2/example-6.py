"""Wide-angle lens, 6 elements, 1.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.086  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.81, 1.5, 1.8348),  # 1
    (3.58, 2.12, None),
    (INF, 0.8, 1.7725),
    (2.8, 0.96, None),
    (17.14, 2.69, 1.7999),  # 5
    (-6.37, 1.55, None),
    (INF, 0.34, None),
    (-422.19, 3.0, 1.755),
    (-5.2, 0.24, None),
    (7.12, 2.89, 1.713),  # 10
    (-2.88, 1.38, 1.9229),
    (-13.27, 2.3, None),
    (INF, 0.4, 1.5168),
    (INF, 0.25, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7580205B2/example-6")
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
