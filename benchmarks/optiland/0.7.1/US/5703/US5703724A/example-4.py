"""Endoscope objective, 0.5 mm, F/5.6, 119 degrees, four single lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.025  # no value depends on it

ROWS = [  # radius, thickness, index
    (19.2005, 0.2501, 1.883),  # 1
    (0.3785, 0.2302, None),
    (111.4488, 1.0768, 1.80518),
    (INF, 0.0357, None),
    (INF, 0.4623, 1.6968),  # 5
    (-0.7769, 0.0948, None),
    (3.2396, 0.4535, 1.6968),
    (-6.6209, 0.5, None),
    (INF, 1.5, 1.5592),
    (INF, 0.105, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703724A/example-4")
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
