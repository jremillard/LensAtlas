"""Projection television lens, 4 lenses, F/1.08, f = 131.43 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2042.4  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.344481, -1.51906e-07, 1.77335e-11, -9.44829e-15, -1.31041e-19),
    2: (0.0, -3.65923e-08, 6.05177e-12, 1.96865e-15, -9.35704e-19),
    7: (-0.82744, -2.34074e-06, 8.17269e-10, -1.45157e-13, 1.50963e-17),
    8: (0.0, -1.35724e-06, 4.21621e-10, -6.44595e-14, 3.93434e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (105.148, 24.0, 1.49294),  # 1
    (-295.628, 23.0, None),
    (-303.011, 20.0, 1.81264),
    (955.215, 46.0, None),
    (129.893, 23.5, 1.72341),  # 5
    (-184.952, 44.0, None),
    (-62.901, 4.0, 1.49294),
    (247.546, 11.3, None),
    (INF, 11.3, 1.50701),
    (-2350.0, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4733953A/embodiment-2")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
