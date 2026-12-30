"""Projection lens for liquid crystal panels, 35.2 mm, F/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 733.3  # of the object

ROWS = [  # radius, thickness, index
    (29.1576, 7.82, 1.839292),  # 1
    (79.1988, 0.3, None),
    (26.8913, 6.0, 1.534302),
    (13.2102, 10.03, None),
    (INF, 6.46, None),  # 5
    (-14.9408, 4.13, 1.855042),
    (82.959, 9.0, 1.776206),
    (-23.7507, 0.3, None),
    (INF, 7.27, 1.839615),
    (-38.0249, 0.3, None),  # 10
    (43.701, 4.81, 1.839615),
    (169.0343, 7.0, None),
    (INF, 32.0, 1.624084),
    (INF, 0.0, None),
    (INF, 0.7, 1.460075),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124978A/embodiment-1")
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
out["image"] = focus(lens)
out["ratio_1"] = None  # this program cannot calculate it
print(json.dumps(out))
