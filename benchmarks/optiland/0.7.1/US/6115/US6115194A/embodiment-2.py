"""Projection lens for liquid crystal panels, 35 mm, F/1.4, version 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 815.8  # of the object

ROWS = [  # radius, thickness, index
    (58.0893, 9.1, 1.808101),  # 1
    (-359.8826, 7.8, None),
    (-101.6593, 3.0, 1.489151),
    (20.0845, 5.10009, None),
    (520.5482, 3.0, 1.489151),  # 5
    (23.3358, 6.0, 1.808101),
    (615.5503, 2.94, None),
    (INF, 8.51, None),
    (-22.7254, 5.0, 1.855065),
    (98.5966, 11.1, 1.71615),  # 10
    (-27.8018, 0.3, None),
    (212.8412, 7.18, 1.808101),
    (-72.0148, 0.3, None),
    (44.6976, 7.04, 1.808101),
    (179.5327, 11.09, None),  # 15
    (INF, 32.0, 1.624089),
    (INF, 0.0, None),
    (INF, 0.7, 1.460076),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115194A/embodiment-2")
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
