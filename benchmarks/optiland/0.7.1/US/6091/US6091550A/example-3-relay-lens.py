"""Illumination relay lens for a projector with reflective liquid crystal panels. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 8.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 9.73, 1.5168),  # 1
    (-184.6971, 191.28, None),
    (74.4435, 17.64, 1.713),
    (-2173.2044, 3.0, None),
    (33.3489, 2.0, 1.61293),  # 5
    (27.1953, 68.22, None),
    (790.1953, 10.0, 1.80518),
    (-141.9485, 18.14, None),
    (47.3658, 10.11, 1.80518),
    (384.3936, 32.5, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091550A/example-3-relay-lens")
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
