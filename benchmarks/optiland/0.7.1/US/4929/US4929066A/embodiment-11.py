"""Telecentric copying lens, 11 elements, magnification -0.865. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 125.5  # of the object

ROWS = [  # radius, thickness, index
    (418.45, 6.8, 1.694),  # 1
    (-144.0, 0.6, None),
    (58.45, 12.3, 1.694),
    (-144.0, 3.8, 1.651),
    (2460.0, 22.4, None),  # 5
    (-76.43, 1.8, 1.613),
    (17.48, 5.0, 1.623),
    (40.49, 40.0, None),
    (114.46, 8.6, 1.62),
    (-86.15, 17.85, None),  # 10
    (-40.49, 5.0, 1.623),
    (-17.48, 1.8, 1.613),
    (76.43, 22.4, None),
    (-2460.0, 3.8, 1.651),
    (144.0, 12.3, 1.694),  # 15
    (-58.45, 0.6, None),
    (144.0, 6.8, 1.694),
    (-418.45, 112.555, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929066A/embodiment-11")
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
