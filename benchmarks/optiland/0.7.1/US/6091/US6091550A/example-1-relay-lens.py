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
DISTANCE = 7.89  # of the object

ROWS = [  # radius, thickness, index
    (INF, 10.0, 1.5168),  # 1
    (-121.7801, 150.0, None),
    (97.9451, 9.29, 1.713),
    (-2177.8901, 27.75, None),
    (37.1586, 3.2, 1.61293),  # 5
    (27.4269, 9.45, None),
    (60.2878, 10.0, 1.80518),
    (230.7167, 6.65, None),
    (41.566, 11.33, 1.80518),
    (589.9775, 32.5, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091550A/example-1-relay-lens")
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
