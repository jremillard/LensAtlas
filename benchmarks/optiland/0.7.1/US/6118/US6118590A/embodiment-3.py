"""Endoscope objective, 3 elements, 0.91404 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.046  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.34, 1.883),  # 1
    (0.675, 0.31, None),
    (0.97, 0.58, 1.74077),
    (INF, 0.03, None),
    (INF, 0.2, None),  # 5
    (INF, 0.62, 1.84666),
    (-1.03, 0.05, None),
    (INF, 0.62, 1.514),
    (INF, 0.3, None),
    (INF, 0.4, 1.5176),  # 10
    (INF, 0.75, 1.53172),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6118590A/embodiment-3")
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
