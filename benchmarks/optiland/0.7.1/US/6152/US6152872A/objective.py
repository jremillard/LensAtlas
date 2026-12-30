"""Arthroscope objective of plastic lenses with a tilting prism. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.06  # no value depends on it
DISTANCE = 5.7  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.7, 1.59),  # 1
    (0.8, 0.7, None),
    (-1.1, 1.0, 1.59),
    (INF, 1.4, 1.59),
    (INF, 1.4, 1.59),  # 5
    (INF, 0.2, None),
    (19.763, 1.0, 1.59),
    (1.5, 1.9, 1.492),
    (-2.062, 0.3, None),
    (4.132, 2.5, 1.492),  # 10
    (-1.5, 1.0, 1.59),
    (4.0, 1.4, 1.492),
    (2.304, 0.6, None),
    (2.391, 2.0, 1.492),
    (-4.3, 1.5, 1.59),  # 15
    (-11.5, 4.8, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6152872A/objective")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
