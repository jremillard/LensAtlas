"""Telephoto lens, 5 elements, 9.54 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.48  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 8.8, 1.883),  # 1
    (INF, 1.2, None),
    (INF, 3.0, 1.8061),
    (INF, 3.0, 1.8061),
    (INF, 0.6, None),  # 5
    (INF, 3.2, 1.8061),
    (INF, 5.0, 1.8061),
    (INF, 1.58058, None),
    (9.0559, 1.9552, 1.72916),
    (-65.9647, 1.0, 1.84666),  # 10
    (67.8415, 1.539, None),
    (INF, 0.03, None),
    (INF, 1.0, 1.494),
    (INF, 0.15, None),
    (7.8606, 3.4204, 1.7725),  # 15
    (-6.6418, 1.0, 1.84666),
    (89.4707, 1.52028, None),
    (-6.2884, 2.0, 1.883),
    (INF, 0.03, 1.51),
    (INF, 1.0, 1.61062),  # 20
    (INF, 0.01, 1.52),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808725B2/example-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
