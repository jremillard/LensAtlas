"""Wynne-Dyson 1x stepper lens, NA 0.30, field radius 16.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 1.79  # of the object

ROWS = [  # radius, thickness, index
    (INF, 26.8, 1.665386),  # 1
    (INF, 10.02, 1.529831),
    (-35.0, 37.6, 1.672503),
    (-74.95, 189.37, None),
    (-264.0, -189.37, "mirror"),  # 5
    (-74.95, -37.6, 1.672503),
    (-35.0, -10.02, 1.529831),
    (INF, -26.8, 1.665386),
    (INF, -1.79, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4391494A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
