"""Endoscope objective for use in water, 6 elements, 0.584 mm, f/3.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.029  # no value depends on it
OBJECT_INDEX = 1.333

ROWS = [  # radius, thickness, index
    (INF, 0.25, 1.7682),  # 1
    (0.639, 0.49, None),
    (-2.461, 0.3, 2.0033),
    (INF, 0.03, None),
    (INF, 0.91, 1.58913),  # 5
    (-0.978, 0.08, None),
    (INF, 0.3, 1.521),
    (INF, 0.03, None),
    (INF, 0.56, 1.883),
    (-2.107, 0.05, None),  # 10
    (2.526, 0.82, 1.6968),
    (-1.667, 0.3, 1.95906),
    (INF, 0.44, None),
    (INF, 0.9, 1.51633),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US9804380B2/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
print(json.dumps(out))
