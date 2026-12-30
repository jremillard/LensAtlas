"""Telecentric rear converter 4x for a video lens f/1.6. Optiland 0.7.1.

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
DISTANCE = -19.82967  # of the object

ROWS = [  # radius, thickness, index
    (20.0, 1.0, 1.713),  # 1
    (11.74, 3.5, 1.595),
    (-28.926, 1.0, None),
    (-21.533, 1.0, 1.796),
    (8.784, 12.312, None),  # 5
    (43.024, 1.0, 1.805),
    (22.856, 2.5, None),
    (72.604, 5.0, 1.516),
    (-12.466, 1.323, None),
    (20.0, 1.0, 1.713),  # 10
    (11.74, 3.5, 1.595),
    (-28.926, 1.0, None),
    (-21.533, 1.0, 1.796),
    (8.784, 12.312, None),
    (43.024, 1.0, 1.805),  # 15
    (22.856, 2.5, None),
    (72.604, 5.0, 1.516),
    (-12.466, 20.99649, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4588265A/embodiment-5")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
