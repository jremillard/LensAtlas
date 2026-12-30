"""Camera lens, 5 elements, 16 mm, f/10.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.02, None),  # 1
    (INF, 1.1, 1.5168),
    (INF, 0.5, None),
    (INF, 0.02, None),
    (INF, 1.1, 1.5168),  # 5
    (INF, 0.5, None),
    (5.766, 2.948, 1.72916),
    (-10.279, 0.444, None),
    (-6.207, 0.7, 1.64769),
    (5.158, 4.036, None),  # 10
    (31.485, 1.906, 1.83481),
    (-12.249, 3.022, None),
    (-5.5, 0.6, 1.62004),
    (-64.086, 0.3, None),
    (-38.253, 1.591, 1.72916),  # 15
    (-7.424, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 0.746, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12270975B2/example-3")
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
