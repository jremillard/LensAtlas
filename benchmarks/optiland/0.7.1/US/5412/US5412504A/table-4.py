"""Objective of a disposable endoscope, seven plastic lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 0.18  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.1, 1.492),  # 1
    (2.1, 0.95, None),
    (INF, 1.0, 1.492),
    (2.0, 1.0052, None),
    (-4.1706, 2.5971, 1.492),  # 5
    (-2.6324, 9.9876, None),
    (16.0841, 2.5, 1.492),
    (-2.8165, 1.0, 1.59),
    (-8.2942, 0.5241, None),
    (2.9956, 2.4989, 1.492),  # 10
    (2.0, 9.935, None),
    (8.1271, 2.25, 1.492),
    (-5.2001, 1.0, 1.59),
    (-22.3952, 4.0857, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5412504A/table-4")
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
