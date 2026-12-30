"""Projector lens 20 times whose lenses shift to straighten a tilted picture. Optiland 0.7.1.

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
DISTANCE = 77.408  # of the object

ROWS = [  # radius, thickness, index
    (164.48982, 11.2, 1.693501),  # 1
    (-187.4162, 0.15, None),
    (48.82848, 10.6, 1.712995),
    (97.82147, 0.15, None),
    (45.68793, 10.8, 1.693501),  # 5
    (88.23173, 1.7, None),
    (146.12539, 4.4, 1.728249),
    (24.25206, 27.6, None),
    (INF, 16.35, None),
    (-53.81325, 1.8, 1.698947),  # 10
    (INF, 2.3, None),
    (INF, 6.7, 1.806098),
    (-44.44294, 2105.14, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5096288A/example-1")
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
out["magnification_G1"] = magnification(lens)
out["magnification_G2"] = magnification(lens)
out["magnification_G3"] = magnification(lens)
out["magnification_G4"] = magnification(lens)
out["magnification_G5"] = magnification(lens)
out["magnification_G6"] = magnification(lens)
print(json.dumps(out))
