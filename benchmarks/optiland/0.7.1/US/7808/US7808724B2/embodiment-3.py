"""Telecentric camera lens for fluorescence, magnification 0.1, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 600.0  # of the object

ROWS = [  # radius, thickness, index
    (151.57, 16.001, 1.68171),  # 1
    (INF, 11.661, 1.62165),
    (74.18, 135.472, None),
    (INF, 30.677, None),
    (INF, 12.33, 1.49217),  # 5
    (-136.82, 15.0, None),
    (INF, 4.0, 1.46301),
    (INF, 15.0, None),
    (98.2, 18.389, 1.65915),
    (-98.2, 9.0, 1.77425),  # 10
    (INF, 109.488, None),
    (23.93, 11.282, 1.75346),
    (INF, 3.5, 1.73861),
    (19.92, 6.5, None),
    (INF, 0.76, 1.52978),  # 15
    (INF, 0.94, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808724B2/embodiment-3")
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
