"""Relay lens chain for rigid endoscopes, seventh embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius, thickness, index
    (51.1053, 3.0, 1.883),  # 1
    (-51.1053, 27.5, None),
    (26.3094, 3.0, 1.7725),
    (-26.3094, 27.5, None),
    (51.1053, 3.0, 1.883),  # 5
    (-51.1053, 4.0, None),
    (INF, 4.0, None),
    (51.1053, 3.0, 1.883),
    (-51.1053, 27.5, None),
    (26.3094, 3.0, 1.7725),  # 10
    (-26.3094, 27.5, None),
    (51.1053, 3.0, 1.883),
    (-51.1053, 4.0, None),
    (INF, 4.0, None),
    (51.1053, 3.0, 1.883),  # 15
    (-51.1053, 25.3913, None),
    (68.257, 3.0, 1.58913),
    (-6.9277, 1.0, 1.84666),
    (-14.8299, 0.5, None),
    (INF, 0.5, None),  # 20
    (14.8299, 1.0, 1.84666),
    (6.9277, 3.0, 1.58913),
    (-68.257, 25.3913, None),
    (51.1053, 3.0, 1.883),
    (-51.1053, 4.0, None),  # 25
    (INF, 0.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6163401A/embodiment-7")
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
out["image"] = focus(lens)
print(json.dumps(out))
