"""Small microscope objective for living tissue, 3x NA 0.5, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it
DISTANCE = 1.0  # of the object

ROWS = [  # radius, thickness, index
    (-8.436, 1.598, 2.0033),  # 1
    (-3.397, 1.61, None),
    (1.933, 1.161, 1.89286),
    (0.919, 1.111, None),
    (-1.796, 2.509, 1.618),  # 5
    (-2.042, 0.139, None),
    (14.931, 1.619, 1.497003),
    (-2.31, 0.946, 1.854779),
    (-5.98, 0.118, None),
    (7.354, 1.581, 1.59522),  # 10
    (-12.587, 0.12, None),
    (3.774, 2.5, 1.816),
    (INF, 1.994, 1.333044),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12653383B2/embodiment-2")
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
out["f1"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
