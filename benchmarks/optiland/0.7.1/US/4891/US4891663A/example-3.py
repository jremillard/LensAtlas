"""Lithography lens for 248 nm, 1:5, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 563.1621  # of the object

ROWS = [  # radius, thickness, index
    (4168.419, 8.0, 1.52113),  # 1
    (200.36, 6.85, None),
    (227.621, 8.0, 1.52113),
    (129.791, 55.0, None),
    (202.93, 24.0, 1.52113),  # 5
    (-203.575, 1.0, None),
    (97.004, 20.0, 1.52113),
    (376.946, 25.0, None),
    (73.952, 20.0, 1.52113),
    (49.693, 45.0, None),  # 10
    (-68.265, 12.0, 1.52113),
    (324.26, 40.0, None),
    (-45.28, 20.0, 1.52113),
    (-63.048, 1.0, None),
    (-382.898, 18.0, 1.52113),  # 15
    (-105.801, 1.0, None),
    (380.662, 16.5, 1.52113),
    (-227.226, 1.0, None),
    (145.429, 18.5, 1.52113),
    (1903.56, 1.0, None),  # 20
    (87.353, 20.0, 1.52113),
    (106.271, 76.08496, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4891663A/example-3")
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
