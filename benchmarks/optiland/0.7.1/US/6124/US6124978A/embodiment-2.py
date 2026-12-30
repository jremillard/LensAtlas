"""Projection lens for liquid crystal panels, 35.2 mm, F/1.7, version 2. Optiland 0.7.1.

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
DISTANCE = 693.9  # of the object

ROWS = [  # radius, thickness, index
    (29.8656, 7.57, 1.839615),  # 1
    (83.5318, 0.93, None),
    (27.1074, 6.0, 1.48914),
    (12.8483, 10.0, None),
    (INF, 6.39, None),  # 5
    (-15.2177, 4.44, 1.855042),
    (80.01, 9.01, 1.776206),
    (-23.9848, 0.3, None),
    (-1512.9132, 6.84, 1.839615),
    (-37.2477, 0.3, None),  # 10
    (43.3879, 5.1, 1.839615),
    (150.9418, 7.0, None),
    (INF, 32.0, 1.624084),
    (INF, 0.0, None),
    (INF, 0.7, 1.460075),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124978A/embodiment-2")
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
