"""Small microscope objective for living tissue, 3x NA 0.5, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.94  # no value depends on it
DISTANCE = 1.22  # of the object

ROWS = [  # radius, thickness, index
    (-13.327, 1.711, 1.816),  # 1
    (-3.163, 1.409, None),
    (1.706, 1.031, 1.854779),
    (0.855, 1.087, None),
    (-1.565, 2.494, 1.6228),  # 5
    (-2.013, 0.12, None),
    (13.725, 2.308, 1.59522),
    (-2.26, 0.943, 1.854779),
    (-7.487, 0.115, None),
    (5.794, 1.318, 1.59522),  # 10
    (-36.342, 0.141, None),
    (3.546, 1.96, 1.816),
    (INF, 2.15, 1.333044),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12653383B2/embodiment-3")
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
