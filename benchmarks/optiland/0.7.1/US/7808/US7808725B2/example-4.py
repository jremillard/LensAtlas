"""Telephoto lens, 6 elements, 9.526 mm, f/2.5. Optiland 0.7.1.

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
    (INF, 0.6, None),
    (INF, 4.1182, 1.8061),
    (INF, 5.824, 1.8061),
    (INF, 4.2, 1.8061),  # 5
    (INF, 1.24452, None),
    (12.438, 2.3374, 1.48749),
    (-9.3097, 1.0, 1.84666),
    (-26.4386, 0.15, None),
    (8.8271, 1.7608, 1.883),  # 10
    (61.0949, 0.08, None),
    (INF, 0.03, None),
    (INF, 1.6, 1.514),
    (INF, 0.15, None),
    (7.6343, 1.0197, 1.883),  # 15
    (3.4606, 2.3058, 1.48749),
    (-448.4619, 1.50841, None),
    (-6.6428, 2.0, 1.883),
    (INF, 0.03, 1.51),
    (INF, 1.0, 1.61062),  # 20
    (INF, 0.01, 1.52),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808725B2/example-4")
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
