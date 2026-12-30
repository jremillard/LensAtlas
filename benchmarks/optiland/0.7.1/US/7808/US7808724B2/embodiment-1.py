"""Telecentric camera lens for fluorescence, magnification 0.5, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 265.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 11.315, 1.75057),  # 1
    (-195.54, 15.0, None),
    (INF, 4.0, 1.46301),
    (INF, 15.0, None),
    (113.28, 17.089, 1.64996),  # 5
    (-113.28, 9.0, 1.80596),
    (INF, 167.186, None),
    (21.3, 12.179, 1.81834),
    (INF, 3.5, 1.87144),
    (18.37, 6.5, None),  # 10
    (INF, 0.76, 1.52978),
    (INF, 0.94, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808724B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
