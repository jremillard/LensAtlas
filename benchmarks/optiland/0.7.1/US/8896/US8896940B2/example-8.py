"""Endoscope objective, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.029  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.9998, 0.25, 1.883),  # 1
    (0.5556, 0.44, None),
    (8.4585, 0.75, 1.72825),
    (-0.6565, 0.25, 1.883),
    (5.6421, 0.04, None),  # 5
    (INF, 0.0, None),
    (3.0775, 0.73, 1.51633),
    (-0.9789, 0.12, None),
    (2.439, 0.76, 1.62041),
    (-0.7143, 0.27, 2.10205),  # 10
    (-1.1813, 0.37, None),
    (INF, 2.0, 1.5592),
    (INF, 0.15, 1.51633),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8896940B2/example-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
