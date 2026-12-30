"""Endoscope objective, 3 elements, 0.50613 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.025  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.90135),  # 1
    (0.46, 0.263, None),
    (INF, 0.4, 1.51118),
    (INF, 0.105, None),
    (1.75, 0.57, 1.84666),  # 5
    (-0.95, 0.02, None),
    (INF, 0.03, None),
    (INF, 0.4, 1.52287),
    (INF, 0.03, None),
    (INF, 0.4, 1.514),  # 10
    (INF, 0.03, None),
    (INF, 0.4, 1.52287),
    (INF, 0.2299, None),
    (1.34, 0.4699, 1.84666),
    (INF, 0.01, 1.56384),  # 15
    (INF, 0.4, 1.511),
    (INF, 0.0085, 1.56384),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6118590A/embodiment-1")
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
out["focus"] = focus(lens)
print(json.dumps(out))
