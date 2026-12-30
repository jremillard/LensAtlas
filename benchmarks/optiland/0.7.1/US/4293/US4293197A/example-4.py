"""Camera lens, 8 elements, 100.25 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (27.638, 3.94, 1.497),  # 1
    (-489.625, 0.03, None),
    (23.812, 3.18, 1.497),
    (98.143, 1.69, None),
    (-1647.706, 1.44, 1.8061),  # 5
    (24.546, 0.03, None),
    (14.079, 4.1, 1.497),
    (43.692, 15.25, None),
    (-14.68, 1.2, 1.79952),
    (5.635, 0.0, None),  # 10
    (5.635, 2.3, 1.5927),
    (-25.015, 9.74, None),
    (-9.497, 0.69, 1.883),
    (-20.143, 0.0, None),
    (-20.143, 2.8, 1.69895),  # 15
    (-9.089, 13.650381, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4293197A/example-4")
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
