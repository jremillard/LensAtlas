"""Relay for a rigid endoscope with a long lens made of liquid, 1:1, NA 0.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.524  # of the object

ROWS = [  # radius, thickness, index
    (13.984, 1.0, 1.64514),  # 1
    (-5.048, 0.895, 1.65569),
    (INF, 26.387, 1.40939),
    (INF, 0.895, 1.65569),
    (5.048, 1.0, 1.64514),  # 5
    (-13.984, 0.1, None),
    (INF, 0.1, None),
    (13.984, 1.0, 1.64514),
    (-5.048, 0.895, 1.65569),
    (INF, 26.387, 1.40939),  # 10
    (INF, 0.895, 1.65569),
    (5.048, 1.0, 1.64514),
    (-13.984, 1.524, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5892625A/embodiment-11")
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
print(json.dumps(out))
