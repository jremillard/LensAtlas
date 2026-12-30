"""Flow cytometer lens 13x NA 0.94 with a glued half ball lens, design 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.39  # no value depends on it
DISTANCE = 0.125  # of the object
OBJECT_INDEX = 1.333

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.458),  # 1
    (INF, 1.9, 1.458),
    (-2.0, 1.0, None),
    (-12.15, 3.0, 1.516),
    (-8.0, 0.5, None),  # 5
    (-12.15, 3.25, 1.516),
    (-8.0, 0.5, None),
    (-25.53, 3.5, 1.516),
    (-14.28, 0.5, None),
    (661.61, 3.5, 1.516),  # 10
    (-25.53, 0.5, None),
    (50.19, 5.5, 1.516),
    (-14.28, 5.0, 1.673),
    (14.28, 5.0, 1.516),
    (-28.2, 82.775, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US7110192B2/table-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
