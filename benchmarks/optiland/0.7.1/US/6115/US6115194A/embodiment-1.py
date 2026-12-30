"""Projection lens for liquid crystal panels, 35 mm, F/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 798.8  # of the object

ROWS = [  # radius, thickness, index
    (78.0824, 7.7, 1.704445),  # 1
    (-346.2385, 0.3, None),
    (37.5533, 6.42, 1.855065),
    (86.9737, 4.92, None),
    (-629.5946, 3.0, 1.855065),  # 5
    (18.5532, 7.51, None),
    (-49.8672, 4.0, 1.489151),
    (74.8754, 6.0, 1.808101),
    (-49.4312, -4.36, None),
    (INF, 16.36, None),  # 10
    (-28.456, 3.0, 1.855065),
    (228.928, 12.04, 1.776205),
    (-27.7681, 0.3, None),
    (125.2737, 5.44, 1.808101),
    (-153.7593, 0.3, None),  # 15
    (46.4771, 5.72, 1.808101),
    (150.9219, 11.26, None),
    (INF, 32.0, 1.624089),
    (INF, 0.0, None),
    (INF, 0.7, 1.460076),  # 20
    (INF, 0.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115194A/embodiment-1")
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
out["ratio_2"] = None  # this program cannot calculate it
print(json.dumps(out))
