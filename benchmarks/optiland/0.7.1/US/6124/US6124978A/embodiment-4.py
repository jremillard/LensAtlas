"""Projection lens for liquid crystal panels, 35.1 mm, F/1.7, version 4. Optiland 0.7.1.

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
DISTANCE = 774.8  # of the object

ROWS = [  # radius, thickness, index
    (26.6959, 8.00091, 1.839319),  # 1
    (60.1955, 0.3, None),
    (24.1386, 5.66029, 1.652217),
    (12.394, 10.0, None),
    (INF, 6.31, None),  # 5
    (-15.0654, 3.92405, 1.761666),
    (73.557, 9.00008, 1.732333),
    (-22.9801, 0.3, None),
    (1526.3124, 10.00356, 1.776205),
    (-38.4678, 0.3, None),  # 10
    (39.1598, 5.00754, 1.808105),
    (115.746, 6.99534, None),
    (INF, 32.0, 1.624084),
    (INF, 0.0, None),
    (INF, 0.7, 1.460075),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124978A/embodiment-4")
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
