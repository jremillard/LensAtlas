"""Relay module of a disposable endoscope, plastic lenses on glass rods, 1:1, second version. Optiland 0.7.1.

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
DISTANCE = 3.0  # of the object

ROWS = [  # radius, thickness, index
    (13.615, 3.0, 1.492),  # 1
    (INF, 44.0, 1.648),
    (INF, 3.0, 1.492),
    (-10.86, 1.0, 1.59),
    (-15.77, 1.0, None),  # 5
    (15.77, 1.0, 1.59),
    (10.86, 3.0, 1.492),
    (INF, 44.0, 1.648),
    (INF, 3.0, 1.492),
    (-13.615, 3.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684629A/table-1")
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
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
