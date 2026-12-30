"""Endoscope objective, 4 elements, 1 mm, f/3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3595, 1.883),  # 1
    (0.7364, 0.6403, None),
    (2.7059, 1.4187, 1.72916),
    (-1.5155, 0.0946, None),
    (INF, 0.3784, 1.52287),  # 5
    (INF, 0.0284, None),
    (INF, 0.5866, 1.52),
    (INF, 0.0946, None),
    (2.2462, 0.9942, 1.6968),
    (-0.9387, 0.249, 1.84666),  # 10
    (-5.832, 0.0946, None),
    (INF, 0.3784, 1.52287),
    (INF, 0.406, None),
    (INF, 0.9461, 1.51633),
    (INF, -0.081073, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/example-3")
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
