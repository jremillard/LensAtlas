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
    (32.7044, 3.6079, 1.522241972243136),  # 1
    (-15.0488, 1.8101, None),
    (-11.9675, 1.5351, 1.7741863477262751),
    (-38.3523, 1.7724, None),
    (10.1568, 4.4491, 1.50289),  # 5
    (-14.1338, 2.7381, 1.7741863477262751),
    (-38.4148, 2.1824, None),
    (4.8765, 3.7852, 1.75549),
    (7.8559, 1.8934, None),
    (INF, 1.2, 1.4977),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4368957A/embodiment-1")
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
