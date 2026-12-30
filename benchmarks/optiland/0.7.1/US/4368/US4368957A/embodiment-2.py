"""Disc objective for an argon laser, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 1  # not given in the patent
EPD = 0.45  # no value depends on it

ROWS = [  # radius, thickness, index
    (32.6695, 3.2362, 1.522241972243136),  # 1
    (-15.4635, 2.0055, None),
    (-12.1539, 1.554, 1.7741863477262751),
    (-37.6936, 0.2, None),
    (9.8044, 4.4889, 1.50289),  # 5
    (-14.5821, 5.0, 1.7741863477262751),
    (-43.0454, 1.0751, None),
    (4.7701, 3.4288, 1.75549),
    (7.7597, 2.0934, None),
    (INF, 1.2, 1.4977),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4368957A/embodiment-2")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
