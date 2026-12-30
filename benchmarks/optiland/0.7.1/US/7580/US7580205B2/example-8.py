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
EPD = 0.092  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.52, 2.17, 1.8348),  # 1
    (3.49, 2.18, None),
    (-169.95, 0.8, 1.7725),
    (2.82, 0.87, None),
    (19.13, 2.9, 1.8467),  # 5
    (-9.65, 1.56, None),
    (INF, 0.33, None),
    (15.54, 2.97, 1.5831),
    (-4.86, 0.15, None),
    (6.13, 2.81, 1.5168),  # 10
    (-2.92, 0.91, 1.9229),
    (-6.07, 3.31, None),
    (INF, 0.4, 1.5168),
    (INF, 0.25, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7580205B2/example-8")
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
