"""Small microscope objective for living tissue, 3x NA 0.5, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1.012  # of the object

ROWS = [  # radius, thickness, index
    (-12.021, 1.663, 1.963),  # 1
    (-3.449, 0.12, None),
    (2.331, 1.911, 1.854779),
    (0.842, 1.025, None),
    (-1.712, 2.5, 1.755),  # 5
    (-2.074, 0.119, None),
    (11.7, 1.525, 1.52841),
    (-2.303, 0.949, 1.854779),
    (-6.446, 0.12, None),
    (5.901, 2.432, 1.52841),  # 10
    (-10.108, 1.624, None),
    (2.562, 2.503, 1.891899),
    (INF, 0.5, 1.333044),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12653383B2/embodiment-1")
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
