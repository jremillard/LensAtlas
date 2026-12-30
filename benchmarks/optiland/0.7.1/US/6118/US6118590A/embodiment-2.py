"""Endoscope objective, 4 elements, 0.9271 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.046  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3428, 1.883),  # 1
    (0.6603, 0.5764, None),
    (INF, 0.4, 1.52287),
    (INF, 0.2, None),
    (5.7, 0.7, 1.75512),  # 5
    (-1.35, 0.1123, None),
    (INF, 0.4, 1.52287),
    (INF, 0.2102, None),
    (3.1923, 0.2566, 1.84666),
    (1.1, 1.2, 1.5176),  # 10
    (-1.7357, 0.377, None),
    (INF, 1.6, 1.5176),
    (INF, 0.4, 1.52287),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6118590A/embodiment-2")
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
