"""Speaker desk projector, 1.6 times, without the two extra lenses. Optiland 0.7.1.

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
DISTANCE = 3.201  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (-0.90131, 1.41e-10, 4.27e-15),
    3: (0.88711, -5.18e-10, -1.01e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.03, 1.4913),  # 1
    (-205.4232, 17.46, None),
    (178.2214, 2.03, 1.4913),
    (INF, 478.9, None),
    (112.047, 12.55, 1.5225),  # 5
    (-112.047, 7.1, None),
    (-59.44, 3.65, 1.5814),
    (221.433, 6.818, None),
    (-99.45, 11.12, 1.5311),
    (-50.9, 764.791, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4561740A/magnification-1.6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
out["track"] = None  # this program cannot calculate it
print(json.dumps(out))
