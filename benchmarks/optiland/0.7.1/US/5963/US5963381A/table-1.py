"""Camera lens, 5 elements, 5.7 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ROWS = [  # radius, thickness, index
    (-38.091, 0.7, 1.57125),  # 1
    (3.504, 0.95, None),
    (-31.367, 2.01, 1.83932),
    (-5.841, 4.01, None),
    (23.2, 2.49, 1.71615),  # 5
    (-6.898, 0.12, None),
    (37.294, 0.7, 1.85503),
    (5.215, 0.35, None),
    (9.966, 2.54, 1.71615),
    (-9.966, 3.84, None),  # 10
    (INF, 4.15, 1.51872),
    (INF, -0.00681, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963381A/table-1")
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
