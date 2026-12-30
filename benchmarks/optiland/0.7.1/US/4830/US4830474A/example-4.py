"""Camera lens, 7 elements, 35.8 mm, f/2.8. Optiland 0.7.1.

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
    (20.86, 3.2, 1.7725),  # 1
    (111.01, 0.97, None),
    (-59.76, 1.37, 1.62588),
    (21.1, 1.77, None),
    (-41.64, 1.44, 1.57099),  # 5
    (57.82, 2.77, 1.7725),
    (-27.22, 1.77, None),
    (INF, 2.2, None),
    (20.52, 3.32, 1.834),
    (-70.75, 0.77, None),  # 10
    (-26.95, 1.46, 1.71736),
    (20.47, 2.54, None),
    (-32.93, 3.65, 1.6935),
    (-15.95, 24.910057, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830474A/example-4")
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
