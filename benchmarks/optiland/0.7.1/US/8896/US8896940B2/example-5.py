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
    (0.58, 0.44, None),
    (INF, 0.75, 1.72825),
    (-0.6452, 0.25, 1.883),
    (INF, 0.04, None),  # 5
    (INF, 0.0, None),
    (INF, 0.75, 1.51633),
    (-0.935, 0.1, None),
    (2.3735, 0.78, 1.62041),
    (-0.7407, 0.27, 1.94595),  # 10
    (-1.3308, 0.34, None),
    (INF, 2.0, 1.5592),
    (INF, 0.15, 1.51633),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8896940B2/example-5")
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
