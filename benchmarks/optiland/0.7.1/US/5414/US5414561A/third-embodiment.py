"""Telecentric lens for magnifications 0.8 to 1.25, third embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 146.42  # of the object

POSITIONS = {  # d3, d6, d9, d12
    1: (68.594, 5.937, 113.029, 146.42),
    2: (93.28, 1.0, 93.28, 146.42),
    3: (113.029, 5.937, 68.594, 146.42),
}


def rows(d3, d6, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (122.11, 3.2, 1.75692),  # 1
        (32.75, 8.0, 1.6935),
        (-117.5, d3, None),
        (-73.05, 1.6, 1.52944),
        (33.4, 3.5, 1.60717),  # 5
        (INF, d6, None),
        (INF, 3.5, 1.60717),
        (-33.4, 1.6, 1.52944),
        (73.05, d9, None),
        (117.5, 8.0, 1.6935),  # 10
        (-32.75, 3.2, 1.75692),
        (-122.11, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5414561A/third-embodiment")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
