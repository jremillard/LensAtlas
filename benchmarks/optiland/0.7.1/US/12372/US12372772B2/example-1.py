"""Endoscope objective, 6 elements, 0.892 mm, f/8.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.045  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.35, 1.88299),  # 1
    (1.1757, 0.58, None),
    (INF, 0.35, 2.001),
    (INF, 0.035, None),
    (INF, 0.33, 1.91082),  # 5
    (0.8922, 1.23, 1.69895),
    (-1.6608, 0.645, None),
    (INF, 0.035, None),
    (INF, 0.89, 1.43875),
    (-1.2133, 0.1, None),  # 10
    (-3.8959, 0.63, 1.83481),
    (-0.7768, 0.35, 2.00069),
    (-1.9004, 0.4003, None),
    (INF, 1.25, 1.55919),
    (INF, 1.25, 1.55919),  # 15
    (INF, 0.4, 1.47144),
    (INF, 0.0181, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372772B2/example-1")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
