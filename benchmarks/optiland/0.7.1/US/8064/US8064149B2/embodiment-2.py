"""Fisheye lens for day and night, 8 elements, 190 degrees, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.078  # no value depends on it

ROWS = [  # radius, thickness, index
    (29.794, 3.801, 1.7724),  # 1
    (7.112, 3.12, None),
    (37.956, 3.089, 1.7724),
    (3.798, 4.071, None),
    (-13.824, 2.725, 1.7616),  # 5
    (-3.99, 0.911, 1.6967),
    (-9.399, 4.205, None),
    (INF, 0.2, None),
    (5.358, 2.011, 1.5687),
    (-4.515, 0.39, None),  # 10
    (-3.527, 0.842, 1.8049),
    (7.737, 0.169, None),
    (15.055, 1.731, 1.6203),
    (-4.573, 0.2, None),
    (8.965, 1.539, 1.6399),  # 15
    (-20.109, 1.986, None),
    (INF, 3.0, 1.5167),
    (INF, 1.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8064149B2/embodiment-2")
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
