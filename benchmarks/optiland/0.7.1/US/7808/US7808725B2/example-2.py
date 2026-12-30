"""Telephoto lens, 6 elements, 9.527 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.48  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 8.8, 1.883),  # 1
    (INF, 1.2, None),
    (INF, 3.0, 1.8061),
    (INF, 3.0, 1.8061),
    (INF, 0.6, None),  # 5
    (INF, 3.2, 1.8061),
    (INF, 5.0, 1.8061),
    (INF, 1.59, None),
    (10.237, 2.2, 1.72916),
    (-22.237, 1.0, 1.84666),  # 10
    (INF, 0.15, None),
    (11.28, 2.0, 1.883),
    (15.136, 0.24, None),
    (INF, 0.03, None),
    (INF, 1.0, 1.494),  # 15
    (INF, 0.15, None),
    (12.361, 2.7, 1.7725),
    (-7.359, 1.0, 1.84666),
    (INF, 1.45, None),
    (-6.963, 2.0, 1.883),  # 20
    (INF, 0.03, 1.51),
    (INF, 1.0, 1.61062),
    (INF, 0.01, 1.52),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808725B2/example-2")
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
