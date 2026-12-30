"""Camera lens, 3 elements, 7 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.4159, 1.0, 1.54814),  # 1
    (5.4595, 7.584, None),
    (INF, 6.72, 1.8061),
    (INF, 1.0, None),
    (INF, 0.3187, None),  # 5
    (4.1585, 1.8069, 1.84666),
    (2.337, 1.9711, 1.51633),
    (-13.2147, 5.2588, None),
    (INF, 4.53, 1.54771),
    (INF, 0.8, 1.5242),  # 10
    (INF, 1.000347, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5648835A/embodiment-10")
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
