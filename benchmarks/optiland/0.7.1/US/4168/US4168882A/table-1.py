"""Rod lens relay for an endoscope, magnification 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 6.7906  # of the object

ROWS = [  # radius, thickness, index
    (12.752, 28.179, 1.5168),  # 1
    (-5.36, 0.248, 1.68893),
    (-9.528, 0.312, None),
    (5.87, 4.327, 1.5168),
    (4.075, 0.512, None),  # 5
    (-4.075, 4.327, 1.5168),
    (-5.87, 0.312, None),
    (9.528, 0.248, 1.68893),
    (5.36, 28.179, 1.5168),
    (-12.752, 6.7907, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4168882A/table-1")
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
print(json.dumps(out))
